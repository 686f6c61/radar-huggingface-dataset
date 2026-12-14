# Sungod005/GraphShield-v5

## Resumen

GraphShield v5 es un ensemble de deteccion estatica de malware para binarios Windows PE (ejecutables `.exe`) que combina extraccion de grafos de flujo de control (CFG) mediante angr y capstone con una red neuronal de grafos basada en GraphSAGE. Lo desarrolla Sungod005 (usuario de Hugging Face vinculado al repositorio GitHub Soorya005/GraphShield-V5) y no es un modelo de lenguaje: es un clasificador binario (benigno/malware) con una capa de triaje en tres zonas (BENIGN, REVIEW, MALWARE).

Cada semilla del ensemble contiene 43.331 parametros, una cifra muy reducida que refleja el enfoque en caracteristicas de grafos de bloques basicos en lugar de bytes crudos. El modelo procesa grafos de flujo de control extraidos con angr 9.2.213 y capstone 5.0.6, aplica reduccion de dimensionalidad PCC y TruncatedSVD sobre el desensamblado TF-IDF de cada bloque basico, y genera un logit de diferencia que se calibra con TemperatureScaler y umbrales especificos para x86 y x64.

Su relevancia actual reside en la transparencia metodologica: el autor documenta explicitamente los conjuntos de desarrollo frente a los de evaluacion, las tasas de abstención y las limitaciones conocidas, algo poco habitual en herramientas de deteccion de malware. El repositorio incluye los pesos de las 5 particiones de validacion cruzada por 3 semillas (43, 44, 45) y una interfaz de trabajo para analistas de amenazas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraphSAGE residual de 3 saltos (ResidualSAGEBlock, hidden=64, dropout=0.5) + JumpingKnowledge + SizeInvariantPooling + AttentionalGraphReadout + MLP de 2 clases + TemperatureScaler |
| Parametros totales | 43.331 por semilla (ensemble de 3 semillas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo sobre grafos, no secuencial) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en coma flotante) |
| Idiomas soportados | No aplica (clasificador de binarios, no modelo linguistico) |
| Licencia | No disponible |
| Formato de pesos | `.pt` (PyTorch), `.joblib` (SVD y escaladores) |
| Entrada | Grafo CFG con caracteristicas de nodo de 44 dimensiones |
| Extraccion de caracteristicas | angr 9.2.213 + capstone 5.0.6, PCC, TruncatedSVD de 32 componentes |
| Ambito de aplicacion | Binarios PE Windows nativos x86 (32 bits) y x64 (AMD64) sin empaquetar |

## Arquitectura y entrenamiento

La arquitectura se compone de bloques ResidualSAGEBlock apilados en tres saltos con dimensionalidad oculta de 64 y dropout de 0.5. La concatenacion JumpingKnowledge agrega las representaciones de cada salto, SizeInvariantPooling normaliza el tamano del grafo para que binarios de distinto numero de nodos sean comparables, y AttentionalGraphReadout pondera la contribucion de cada nodo al embedding final. Sobre ese embedding se aplica un MLP de dos clases y un TemperatureScaler que calibra los logits por semilla.

Las caracteristicas de nodo son 44 dimensiones: 12 caracteristicas estructurales, de flujo de control y de resumen de instrucciones, mas 32 componentes de TruncatedSVD calculados sobre TF-IDF del desensamblado de bloques basicos (archivo `weights/fitted_svd_32_v5.joblib`). No se emplean bytes crudos, cadenas, cabeceras Rich ni simbolos de API Win32. El ensemble promedia la diferencia de logits (`z_mal - z_ben`) entre las semillas 43, 44 y 45, con umbrales calibrados sobre logits OOF agrupados de las tres semillas: `low = min(0, mal_q0.05)` y `high = max(0, ben_q0.98)`. Los umbrales resultantes son, para x86, BENIGN < -1.3534, REVIEW en [-1.3534, +2.7996) y MALWARE >= +2.7996; para x64, BENIGN < -3.0552, REVIEW en [-3.0552, +2.9423) y MALWARE >= +2.9423.

El entrenamiento utiliza una validacion cruzada de 5 particiones disjuntas por familia y proveedor con 3 semillas, sobre un total de 2.841 muestras OOF. El autor documenta que los conjuntos `holdout_*` y `sealed_*` son conjuntos de desarrollo usados para preseleccion, expansiones de dataset y decisiones de promocion, no conjuntos de test libres de fuga. Ademas, la particion 0 (`canonical_test`, n=563) se incluyo en el pool OOF (19,8%) usado para ajustar los umbrales.

## Capacidades

- Clasificacion binaria de binarios PE Windows (x86 y x64) en benigno o malware mediante inferencia sobre grafos de flujo de control.
- Triaje en tres zonas (BENIGN, REVIEW, MALWARE) con umbrales calibrados por arquitectura.
- Abstencion previa a la inferencia GNN para binarios empaquetados, ensamblados .NET/CLR, instaladores, scripts congelados, DLLs y timeouts de extraccion, mediante `StaticPEInspector` (`src/models/abstention.py`).
- Ensemble de 3 semillas con calibracion de temperatura por semilla para reducir la sobreconfianza.
- Extraccion de caracteristicas estatica sin ejecucion del binario (analisis estatico puro).
- Integracion con una interfaz de trabajo para analistas de amenazas (Threat Analyst Workbench UI) incluida en el repositorio GitHub.
- Pesos disponibles para las 5 particiones de validacion cruzada y las 3 semillas, lo que permite reproducir la evaluacion completa.

## Casos de uso

- Triaje automatizado en un SOC: el modelo clasifica binarios PE entrantes en benigno, revision o malware, derivando solo los casos REVIEW al analista humano y reduciendo la carga manual gracias a la zona de abstención.
- Analisis estatico previo a la ejecucion en sandbox: al no ejecutar el binario, permite descartar muestras antes de enviarlas a un entorno dinamico, ahorrando coste computacional y reduciendo el riesgo de evasion.
- Filtrado en pasarelas de correo o descargas: integrado como paso de clasificacion sobre adjuntos `.exe`, con la ventaja de que los binarios empaquetados o .NET se abstienen automaticamente y no generan falsos positivos por extraccion fallida.
- Enriquecimiento de pipelines de threat intelligence: el logit calibrado y la zona asignada pueden incorporarse como senal adicional junto a firmas YARA o hashes, aportando una dimension estructural (CFG) que las firmas no capturan.
- Investigacion academica en deteccion basada en grafos: el repositorio incluye los pesos de las 5 particiones y 3 semillas, lo que facilita la reproducibilidad y la comparacion con otras tecnicas de GNN sobre CFG.
- Formacion y evaluacion de analistas: la interfaz Threat Analyst Workbench permite revisar casos REVIEW y contrastar la decision del modelo con el analisis manual, sirviendo como herramienta docente.
- Deteccion de variantes por estructura de control: al basarse en el grafo de flujo de control y no en bytes, el modelo puede generalizar mejor ante variantes que modifican cadenas o cabeceras pero conservan la estructura del codigo.

## Benchmarks y rendimiento

Resultados de validacion cruzada OOF de 3 semillas y 5 particiones, disjunta por familia y proveedor (n = 2.841, umbral p = 0.5):

| Metrica | Valor |
|---|---|
| Accuracy | 84,85% ± 0,50% |
| Precision | 80,49% ± 0,75% |
| Recall (TPR) | 83,43% ± 2,70% |
| F1 | 81,91% ± 0,95% |
| ROC-AUC | 0,9300 ± 0,0022 |
| ROC-AUC x86 | 0,9643 ± 0,0023 |
| ROC-AUC x64 | 0,8770 ± 0,0072 |

Resultados en conjuntos de desarrollo (no libres de fuga, segun el autor):

| Conjunto | n | Resultado |
|---|---|---|
| holdout_x64_benign_fpr | 342 | FPR aceptado 0,00% (0/234 aceptados, 31,6% REVIEW) |
| holdout_v4_third_party | 22 | FPR aceptado 0,00% (86,4%/95,5% REVIEW) |
| sealed_benign | 83 | FPR aceptado 0,00% (0/39 aceptados, 53,0% REVIEW) |
| sealed_malware | 37 | Recall MALWARE 16/37 = 43,24%; TPR aceptado 94,12% (16/17) |
| holdout_v2_third_party | 39 | 2/39 MALWARE (FPR global 5,13%) |
| holdout_v3_toolchain | 16 | 4/16 MALWARE (FPR global 25,00%) |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB. El modelo tiene 43.331 parametros por semilla y el ensemble completo ocupa unos pocos cientos de kilobytes en disco; la carga en memoria es despreciable.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente para la inferencia del GNN; una GPU solo aportaria ventajas marginales en el paso de extraccion de caracteristicas.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU, y en CPU sin problema.
- Opciones de despliegue: PyTorch y PyTorch Geometric directamente; el repositorio GitHub incluye el pipeline completo, `StaticPEInspector` y la interfaz Threat Analyst Workbench. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El cuello de botella previsible es la extraccion CFG con angr, no la inferencia del GNN.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Existen aproximaciones de deteccion de malware basadas en grafos (por ejemplo, MalwareGNN o GNN sobre CFG publicadas en literatura academica), pero no se han facilitado sus metricas ni configuraciones para una comparacion rigurosa en esta ficha. Se indica por tanto "no disponible" para la comparativa cuantitativa.

## Limitaciones y advertencias

- Tasas de REVIEW elevadas (aproximadamente 38-57%), lo que limita la automatizacion total y exige intervencion humana en una fraccion importante de los casos.
- FPR benigno OOF elevado en binarios compilados con Go (`go_buildinfo`, 77,1%) y Rust (`rust_*`, 43,7%), lo que puede generar falsos positivos sistematicos en software moderno escrito en esos lenguajes.
- Caida de AUC en binarios con mas de 20.000 nodos (0,8185), lo que reduce la fiabilidad en ejecutables de gran tamano.
- Recall zero-shot bajo en la particion 2 para CobaltStrike (54,90%), lo que sugiere menor capacidad ante familias no vistas.
- Sensibilidad a la configuracion de extraccion: un desplazamiento medio de logit de +1,7974 y 12,7 de 99 volteos en la prueba espejo con CFGFast sin normalizar.
- Los conjuntos `holdout_*` y `sealed_*` son conjuntos de desarrollo, no test libres de fuga; las metricas sobre ellos pueden estar optimistas.
- La particion `canonical_test` (19,8% del pool) se uso para ajustar los umbrales de triaje, lo que introduce una fuga parcial en la calibracion.
- Ambito restringido a binarios PE nativos x86 y x64 sin empaquetar; DLLs, instaladores, .NET/CLR, scripts congelados y binarios empaquetados se abstienen.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si existe riesgo de clasificacion erronea con consecuencias de seguridad.
- El modelo es un clasificador auxiliar, no un antivirus completo; no debe usarse como unica capa de defensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sungod005/GraphShield-v5
- Repositorio GitHub: https://github.com/Soorya005/GraphShield-V5
- Documentacion de angr: https://angr.io/
- Documentacion de capstone: https://www.capstone-engine.org/
- PyTorch Geometric: https://pytorch-geometric.readthedocs.io/
