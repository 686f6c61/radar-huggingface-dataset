# orange4664/DPA-4.5-PhysMuon

## Resumen

DPA-4.5-PhysMuon es un repositorio de potenciales interatomicos de aprendizaje automatico (MLIP) basados en la arquitectura DPA4 / DPA-4.5 de DeepModeling, entrenados por el grupo de Yinze Hu, Hongjun Xiang, Xingao Gong y Hongyu Yu (Universidad de Fudan) con el optimizador PhysMuon. El repositorio, publicado por el usuario orange4664, contiene dos checkpoints concretos: `DPA-4.5-Pro-OAM-PhysMuon` (entrenado en OMat24 y refinado sobre MPtrj + sAlex) y `DPA-4.5-Plus-MPtrj-PhysMuon` (entrenado sobre MPtrj), junto con los artefactos de prediccion del benchmark Matbench Discovery.

El modelo resuelve el problema de estimar energias y fuerzas de sistemas atomicos con precision cercana a DFT a un coste computacional muy inferior, lo que permite acelerar cribados de materiales, optimizacion geometrica, calculo de fonones, elasticidad y dinamica molecular. Es relevante ahora porque publica artefactos de evaluacion completos (los 11 canonicos de Matbench Discovery) en FP32 estricto IEEE-754 sobre H100, con divulgacion explicita de cualquier seleccion informada por el conjunto de test, algo poco habitual y valioso para reproducibilidad.

Los pesos ocupan entre 50,3 MB y 81,5 MB por checkpoint (repo total de 0,5 GB), lo que facilita su despliegue en infraestructura modesta comparado con modelos de lenguaje de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPA4 / DPA-4.5 (potencial interatomico de red neuronal, deepmd-kit) |
| Parametros totales | no disponible (tamano de checkpoint: 81,5 MB para Pro-OAM y 50,3 MB para Plus-MPtrj) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo atomistico, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints EMA en `.pt`, sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC-BY-4.0 (pesos); codigo de inferencia deepmd-kit bajo LGPL-3.0 |
| Formato de pesos | `.pt` (checkpoint EMA, solo pesos, sin estado del optimizador) |

## Arquitectura y entrenamiento

Los modelos emplean las arquitecturas DPA4 / DPA-4.5 de DeepModeling (arXiv:2606.02419), implementadas en `deepmd-kit`. Son potenciales interatomicos de red neuronal que predicen energia y fuerzas a partir de entornos atomicos, entrenados para reproducir referencias DFT. El repositorio incluye dos variantes con datos de entrenamiento distintos: `DPA-4.5-Pro-OAM-PhysMuon` se entrena primero en OMat24 y se refina sobre MPtrj + sAlex (checkpoint `model_ema.ckpt-32668.pt`), mientras que `DPA-4.5-Plus-MPtrj-PhysMuon` se entrena sobre MPtrj (checkpoint `best_ema.ckpt-521241.t-1.pt`).

La innovacion principal es el uso del optimizador PhysMuon (arXiv:2608.22994, repositorio `orange4664/physmuon`), desarrollado por el grupo autor. Los checkpoints se publican como EMA (media movil exponencial de pesos) y los artefactos de evaluacion se generaron con los runners sin modificar de `janosh/matbench-discovery@e850159`, en FP32 estricto IEEE-754 (TF32 y AMP desactivados) sobre NVIDIA H100 80GB con `deepmd-kit@7405bd8ce1d07720dabf90c5bdd407f8022828a9`. El numero total de tokens o configuraciones de entrenamiento, la composicion exacta del dataset y si hubo etapas de ajuste adicional no estan documentados en la informacion disponible.

## Capacidades

- Prediccion de energia y fuerzas de sistemas atomicos (potencial interatomico de proposito general).
- Optimizacion geometrica de estructuras cristalinas (`geo_opt`).
- Calculo de propiedades de fonones y conductividad termica (`phonons/kappa_103`).
- Prediccion de moleculas diatomicas (`diatomics`) y simulacion de dinamica molecular (`md`).
- Evaluacion en el pipeline completo de Matbench Discovery (descubrimiento de materiales estables).
- Compatible con `deepmd-kit` como motor de inferencia.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Cribado de materiales para baterias: usar el modelo para relajar grandes conjuntos de estructuras candidatas y filtrar por energia de formacion antes de validar con DFT, acelerando el descubrimiento de electrodos.
- Prediccion de estabilidad termodinamica: aplicar los artefactos de Matbench Discovery para estimar la energia por atomo y comparar con la linea de convex hull en bases de datos de materiales.
- Calculo de propiedades de fonones: emplear `phonons/kappa_103` para estimar conductividad termica y estabilidad dinamica de candidatos termoelectricos.
- Simulacion de dinamica molecular clasica acelerada: usar el potencial como fuerza interatomica en trayectorias de MD a coste muy inferior al de primeros principios.
- Optimizacion geometrica de catalizadores y superficies: relajar estructuras con adsorbatos para precribado de sitios activos.
- Estudio de moleculas diatomicas: emplear el artefacto `diatomics` para validar curvas de energia potencial y propiedades de enlace.
- Integracion en pipelines de investigacion automatizada: cargar los checkpoints `.pt` en `deepmd-kit` dentro de flujos de simulacion reproducibles a partir de los runners de `matbench-discovery`.

## Benchmarks y rendimiento

La model card indica que se publican los 11 artefactos canonicos de prediccion de Matbench Discovery (`discovery`, `geo_opt`, `phonons/kappa_103`, `diatomics`, `md`) generados en FP32 estricto sobre H100, pero no incluye los valores numericos (por ejemplo, F1, MAE, kappa_103) en la informacion proporcionada. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible (solo se confirma la existencia de los artefactos de prediccion en el repositorio).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle; los checkpoints son pequenos (50,3 MB y 81,5 MB), por lo que la huella de pesos es baja y el consumo dependera del tamano del sistema atomico evaluado y del tamano de lote.
- GPU recomendadas: los artefactos se generaron en NVIDIA H100 80GB, pero el tamano de los pesos permite ejecucion en GPU consumer.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con pocos GB de VRAM, aunque no hay cifras de consumo publicadas para sistemas de gran celda.
- Opciones de despliegue: `deepmd-kit` (motor oficial) como opcion principal. No se documentan conversiones a llama.cpp, Ollama, vLLM ni TGI (no aplica a un MLIP).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo / arquitectura | Tamano de checkpoint | Dataset de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DPA-4.5-PhysMuon (este repo, Pro-OAM) | MLIP DPA-4.5 | 81,5 MB | OMat24 → MPtrj + sAlex | CC-BY-4.0 | Hugging Face |
| DPA-4.5-PhysMuon (este repo, Plus-MPtrj) | MLIP DPA-4.5 | 50,3 MB | MPtrj | CC-BY-4.0 | Hugging Face |
| DPA-4.x oficiales de DeepModeling | MLIP DPA-4.x | no disponible | no disponible | no disponible | repos oficiales de DeepModeling |
| DPA-4.0.1-Pro-MPtrj-PhysMuon | MLIP DPA-4.0.1 | no disponible | MPtrj | CC-BY-4.0 (segun repo enlazado) | `orange4664/DPA-4.0.1-Pro-MPtrj-Physmuon` |

Los autores declaran explicitamente que estos modelos son entradas independientes y no sustituyen a los modelos DPA-4.x oficiales de DeepModeling. No se han proporcionado resultados numericos para comparar rendimiento entre las variantes.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo de vision: no genera texto, no hace tool calling y no soporta razonamiento conversacional.
- Los resultados de benchmark no se acompañan de cifras en la model card: hay que descargar y procesar los artefactos para obtener metricas concretas.
- El repositorio incluye un archivo `test_set_disclosure_<model_key>.md` que documenta posibles pasos de seleccion informados por el conjunto de test; conviene revisarlo antes de comparar de forma justa con otros modelos.
- Los pesos estan en formato `.pt` (EMA) y requieren `deepmd-kit`, no hay conversion publicada a formatos de inferencia generica.
- No se documentan sesgos, cobertura quimica del dataset ni rangos de temperatura/presion validos; fuera de las dominios de entrenamiento (OMat24, MPtrj, sAlex) la precision puede degradarse.
- Uso comercial permitido por CC-BY-4.0 con atribucion; el codigo de inferencia `deepmd-kit` es LGPL-3.0, con implicaciones distintas si se distribuye modificado.
- No hay metricas de latencia ni throughput publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orange4664/DPA-4.5-PhysMuon
- Repositorio relacionado: https://huggingface.co/orange4664/DPA-4.0.1-Pro-MPtrj-Physmuon
- Paper PhysMuon: https://arxiv.org/abs/2608.22994
- Paper DPA4 / DPA-4.5: https://arxiv.org/abs/2606.02419
- Codigo PhysMuon: https://github.com/orange4664/physmuon
- deepmd-kit: https://github.com/deepmodeling/deepmd-kit
- Matbench Discovery: https://github.com/janosh/matbench-discovery
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode
