# oteam/ofold-high-constraint

## Resumen

OFold-High-Constraint es un modelo de prediccion de estructura biomolecular a nivel atomico desarrollado por Valhalla Technology (publicado bajo el usuario `oteam` en Hugging Face). Predice la estructura tridimensional de proteinas, acidos nucleicos (RNA y DNA), moleculas pequenas y sus complejos, combinando embeddings de atomos y tokens con un tronco Pairformer condicionado por MSA, embeddings de plantillas, difusion de coordenadas y cabezas de confianza.

La variante High-Constraint extiende OFold-High anadiendo condicionamiento aprendido en el tronco mediante canales de interaccion `SITE` (pertenencia dirigida a interfaz) y `CONTACT` (contactos simetricos por distancia minima entre atomos pesados <= 4,5 A), inyectados en la representacion inicial de pares a traves de capas de proyeccion inicializadas a cero y sin sesgo. Esto permite incorporar restricciones experimentales o previas de interfaz directamente en la prediccion.

El modelo tiene 2.457.938.816 parametros totales, emplea una arquitectura Pairformer con mezcla de expertos enrutada (64 expertos, 7 activos por capa), 32 bloques Pairformer, 10 pasadas de tronco y 200 pasos de muestreo. Su relevancia radica en que ofrece prediccion de estructura all-atom con restricciones de interaccion de forma abierta bajo licencia AGPL-3.0, un nicho historicamente dominado por AlphaFold y modelos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pairformer con mezcla de expertos enrutada (MoE), difusion de coordenadas y cabezas de confianza |
| Parametros totales | 2.457.938.816 |
| Parametros activos | 7 expertos activos de 64 por capa enrutada (parametros activos exactos: no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (mencionado en el ejemplo de uso); otros no disponibles |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,8 GB |
| Bloques Pairformer | 32 |
| Tamano de representacion single | 384 |
| Tamano de representacion pair | 512 |
| Expertos enrutados / activos | 64 / 7 |
| Pasadas de tronco | 10 |
| Pasos de muestreo | 200 |
| Condicionamiento de interaccion | `SITE` / `CONTACT` (umbral 4,5 A) |

## Arquitectura y entrenamiento

OFold combina embeddings de atomos y de tokens con un tronco Pairformer reciclado y condicionado por MSA, embeddings de plantillas, difusion de coordenadas y cabezas de confianza. Emplea una mezcla de expertos enrutada con 64 expertos y 7 activos por capa, con un experto compartido por cada capa enrutada. El tronco se ejecuta en 10 pasadas y la generacion de coordenadas se realiza mediante difusion con 200 pasos de muestreo.

OFold-High-Constraint anade condicionamiento de interacciones aprendido: canales `SITE` dirigidos para pertenencia a interfaz y canales `CONTACT` simetricos por distancia minima entre atomos pesados <= 4,5 A. Estos se inyectan en la representacion inicial de pares mediante capas de proyeccion inicializadas a cero y sin sesgo (`interaction_site`, `interaction_contact`). Cuando no se suministran restricciones de interaccion, las caracteristicas de interaccion quedan a cero y el tronco base de OFold-High permanece inalterado. La configuracion se activa en `model.json` con `"interactions": {"enabled": true, "schema_version": 1, "threshold": 4.5, ...}` y en `processor.json` con `"interactions": true`.

El entrenamiento utiliza objetivos de eliminacion de ruido de coordenadas, geometricos y de distograma para prediccion de estructura all-atom. Los datos de entrenamiento provienen de estructuras biomoleculares del PDB y de estructuras de destilacion de MGnify, BindingDB y AlphaFold DB. No se especifica el numero total de tokens ni el detalle de fases de RLHF/DPO (no disponible).

## Capacidades

- Prediccion de estructura all-atom de proteinas, RNA, DNA y moleculas pequenas, asi como de sus complejos.
- Condicionamiento por restricciones de interaccion de interfaz (`SITE` y `CONTACT`) con umbral de 4,5 A entre atomos pesados.
- Soporte de restricciones de distancia TFG mediante la opcion `--constraints` de la CLI.
- Generacion de multiples muestras por entrada (`num_samples`) con control de semilla (`seed`).
- Direccionamiento nativo 0-based `(instance, component[, atom])` para especificar restricciones.
- Cabezas de confianza para evaluar la calidad de la prediccion.
- Soporte de inferencia en bfloat16.
- No es un modelo linguistico: no dispone de capacidades de generacion de texto, tool calling ni agentes.

## Casos de uso

- Prediccion de complejos proteina-proteina con restricciones de interfaz conocidas: el modelo permite fijar que residuos de una cadena contactan con otra mediante los canales `SITE` y `CONTACT`, lo que ayuda a resolver la orientacion relativa de las subunidades cuando la informacion experimental (por ejemplo, mutagénesis o crosslinking) es parcial.
- Modelado de complejos proteina-ADN o proteina-RNA: la prediccion all-atom de acidos nucleicos junto con proteinas permite estudiar sitios de union, factores de transcripcion o ribonucleoproteinas con restricciones de contacto especificas.
- Prediccion de estructura con datos de crosslinking MS: los contactos derivados de espectrometria de masas (pares de residuos con distancia maxima) se traducen directamente en restricciones `CONTACT` con umbral de 4,5 A, aprovechando que el modelo fue disenado para condicionarse por estas senales.
- Integracion en pipelines de biologia estructural: la libreria `ofold` y la CLI (`ofold pred`) permiten ejecutar predicciones por lotes con manifiestos JSON, lo que facilita su inclusion en flujos automatizados de analisis estructural.
- Diseno racional de interfaz y mutagénesis: al poder imponer que residuos concretos pertenezcan a la interfaz (`SITE`), se pueden evaluar hipotesis sobre el efecto de mutaciones en la formacion de complejos antes de validacion experimental.
- Analisis de moleculas pequenas y ligandos en bolsillos: la capacidad all-atom con moleculas pequenas permite predecir poses de union y estudiar interacciones ligando-receptor con restricciones de contacto.
- Validacion de modelos estructurales previos: las cabezas de confianza y la posibilidad de generar varias muestras con semillas distintas permiten estimar la incertidumbre de la prediccion en regiones concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.457.938.816 parametros en bfloat16 (2 bytes por parametro), los pesos ocupan aproximadamente 4,9 GB; sumando activaciones y estados del tronco Pairformer y del proceso de difusion, se estima un rango de 12 a 24 GB de VRAM, aunque no se proporcionan cifras oficiales (no disponible).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de pesos y tipo de modelo, cabria esperar GPU de datacenter como A100 o H100 para ejecuciones comodas, pero no hay confirmacion oficial.
- Cabe en GPU de consumo: no disponible; el peso en bfloat16 (unos 4,9 GB) sugiere que podria caber en GPUs de 16-24 GB (por ejemplo, RTX 4090), pero no se confirma.
- Opciones de despliegue: libreria `ofold` (`pip install oteam-ofold` o desde codigo fuente) y CLI `ofold pred`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|
| OFold-High-Constraint | 2.457.938.816 | Prediccion all-atom con condicionamiento `SITE`/`CONTACT` (4,5 A) | AGPL-3.0 | Hugging Face (`oteam/ofold-high-constraint`) |
| OFold-High | no disponible | Prediccion all-atom sin condicionamiento de interaccion | AGPL-3.0 | Hugging Face (`oteam/ofold-high`) |
| OFold-Medium | no disponible | Variante media de la familia OFold | AGPL-3.0 | Hugging Face (`oteam/ofold-medium`) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos externos comparables (AlphaFold, ESMFold u otros) en la informacion proporcionada, por lo que no se incluye comparacion cuantitativa con ellos.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red puede requerir liberar el codigo fuente modificado. Revisar `license.md` y `license-faq.md` antes de integrarlo en produccion.
- Riesgo de alucinacion estructural: como todo predictor de estructura, puede generar conformaciones plausibles pero incorrectas, especialmente en regiones desordenadas o sin cobertura de MSA; las cabezas de confianza deben usarse para filtrar.
- Dependencia de restricciones: el condicionamiento `SITE`/`CONTACT` solo aporta informacion si las restricciones son correctas; restricciones erroneas pueden sesgar la prediccion.
- Umbral fijo de contacto de 4,5 A entre atomos pesados: los contactos con distancias mayores no se representan como tales.
- Cobertura de idiomas: no aplica (modelo no linguistico); no hay informacion sobre sesgos biologicos especificos.
- Sin benchmarks publicados en la informacion disponible: no es posible verificar el rendimiento frente a alternativas.
- Modelo recien publicado (0 descargas, 0 likes en el momento de la consulta): ecosistema y validacion comunitaria limitados.
- No se documentan requisitos exactos de VRAM ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/ofold-high-constraint
- Variante OFold-Medium: https://huggingface.co/oteam/ofold-medium
- Variante OFold-High: https://huggingface.co/oteam/ofold-high
- Codigo fuente (GitHub): https://github.com/OTeam-AI4S/OFold
- Issues del repositorio: https://github.com/OTeam-AI4S/OFold/issues
- Licencia: license.md y license-faq.md en el repositorio de Hugging Face
