# ramithuh/admet-ai-webgpu

## Resumen

ADMET-AI WebGPU es un paquete de pesos en formato safetensors preparado para ejecutar el modelo ADMET-AI directamente en el navegador mediante WebGPU. No es un modelo de lenguaje, sino un ensamblado de 10 redes neuronales de grafos moleculares (D-MPNN de Chemprop v2) que predicen conjuntamente 41 propiedades ADMET (absorcion, distribucion, metabolismo, excrecion y toxicidad) a partir de la estructura quimica de un farmaco.

Lo publica el usuario ramithuh y deriva del proyecto upstream swansonk14/admet_ai (version v_2.0.1, commit c65bf04), mantenido por el laboratorio de Swanson et al. (Bioinformatics, 2024). Su relevancia radica en que permite inferencia de quimioinformatica sin servidor ni GPU dedicada: los pesos se dividen en shards de 25 MB o menos y se ofrecen en tres precisiones (int8, fp16 y fp32) para cargarse en un navegador con WebGPU.

El repositorio ocupa 0.0 GB segun la plataforma, con tres variantes de pesos de aproximadamente 3.2 MB (int8), 6.3 MB (fp16) y 13 MB (fp32). No incluye codigo de inferencia, tokenizador ni pipeline declarado: es exclusivamente un bundle de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 10 D-MPNN (Chemprop v2) sobre grafos moleculares |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos, no secuencial) |
| Tipos de cuantizacion | INT8 simetrico por fila con escalas F32, FP16, FP32 |
| Idiomas soportados | no aplica (entrada: SMILES) |
| Licencia | MIT |
| Formato de pesos | safetensors (shards <= 25 MB) |

## Arquitectura y entrenamiento

El modelo subyacente es ADMET-AI, un ensemble de 10 modelos Chemprop v2 de tipo D-MPNN (Directed Message Passing Neural Network) que operan sobre grafos moleculares construidos a partir de SMILES. Cada modelo predice un subconjunto de los 41 endpoints ADMET, y el ensemble agrega las predicciones. Los pesos publicados aqui son los del ensemble ya entrenado, reorganizados en tres precisiones: int8 con cuantizacion simetrica por fila y escalas F32 colocadas junto a los pesos, fp16 con normas y sesgos en FP32, y fp32 como referencia.

No se detalla en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si hubo ajuste fino con RLHF o DPO (no aplica a este tipo de modelo). La innovacion tecnica destacable es el empaquetado para WebGPU: shards de 25 MB o menos, verificacion contra PyTorch/Chemprop sin modificar y comprobacion bit-exacta frente a RDKit en 24/24 SMILES adversariales.

## Capacidades

- Prediccion de 41 endpoints ADMET a partir de SMILES: absorcion, distribucion, metabolismo, excrecion y toxicidad.
- Inferencia en navegador mediante WebGPU (Chromium Vulkan verificado en NVIDIA GB10).
- Tres niveles de precision seleccionables (int8, fp16, fp32) para equilibrar tamano y fidelidad numerica.
- Verificacion numerica frente a la implementacion de referencia: relRMS de 1.62e-7 (fp32), 1.11e-7 (fp16) y 1.20e-7 (int8) en 19/19 tests.
- Cross-check con PyTorch sobre farmacos no vistos: relRMS 8.38e-8 en 4 farmacos x 41 endpoints.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo de regresion sobre grafos.

## Casos de uso

- Cribado temprano de candidatos en drug discovery: dado un conjunto de SMILES, el modelo devuelve 41 propiedades ADMET por molecula para priorizar compuestos antes de sintesis o ensayos in vitro.
- Herramienta web interactiva sin backend: al ejecutarse en WebGPU, permite a un quimico pegar SMILES en una pagina y obtener predicciones sin enviar estructuras a un servidor externo.
- Filtrado de librerias combinatorias en el navegador: con pesos int8 de 3.2 MB, se puede procesar lotes de moleculas en cliente para descartar compuestos con toxicidad o permeabilidad desfavorables.
- Integracion en cuadernos o pipelines de CI quimica: los safetensors se cargan con PyTorch/Chemprop en servidor para validar resultados frente a la version WebGPU.
- Educacion y demostraciones: el bundle permite mostrar el funcionamiento de un D-MPNN y de la cuantizacion int8/fp16 en un entorno reproducible y ligero.
- Auditoria de reproducibilidad: la verificacion bit-exacta frente a RDKit y el cross-check con PyTorch facilitan comparar predicciones entre entornos y detectar regresiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de verificacion numerica frente a la implementacion de referencia (relRMS entre 8.38e-8 y 1.62e-7 y 24/24 SMILES bit-exactos frente a RDKit), no metricas de calidad predictiva como AUC, RMSE o exactitud por endpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en cualquiera de las tres precisiones (pesos de 3.2 MB en int8, 6.3 MB en fp16 y 13 MB en fp32, mas overhead de activaciones y del runtime WebGPU).
- GPU recomendadas: cualquier GPU con soporte WebGPU; verificado en NVIDIA GB10 con Chromium sobre Vulkan.
- Cabe en GPU consumer y en GPUs integradas con WebGPU; tambien en CPU mediante PyTorch/Chemprop si se usa la variante fp32.
- Opciones de despliegue: navegador con WebGPU (Chromium), o servidor con PyTorch y Chemprop v2 cargando los safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADMET-AI WebGPU (este) | Ensemble 10 D-MPNN, 41 endpoints | no disponible | no aplica | MIT | Hugging Face (pesos) |
| ADMET-AI upstream (swansonk14/admet_ai) | Ensemble 10 D-MPNN, 41 endpoints | no disponible | no aplica | MIT | GitHub + PyPI |
| Chemprop v2 | D-MPNN generico | no disponible | no aplica | MIT | GitHub + PyPI |

La diferencia principal frente al upstream es el empaquetado: shards de 25 MB o menos, tres precisiones y ejecucion en WebGPU. No se dispone de datos de rendimiento predictivo para comparar calidad entre variantes.

## Limitaciones y advertencias

- Modelo de regresion sobre grafos: no genera texto ni mantiene conversaciones; cualquier uso como LLM es invalido.
- La calidad predictiva de los 41 endpoints no se documenta en la informacion disponible; no se puede asumir equivalencia con la version upstream sin validacion propia.
- La cuantizacion int8 introduce error numerico (relRMS 1.20e-7 reportado), aceptable segun la verificacion, pero conviene usar fp32 como referencia en casos criticos.
- Depende de WebGPU: navegadores sin soporte o sin GPU compatible no pueden ejecutar el bundle.
- Entrada limitada a SMILES validos; la model card reporta 24/24 SMILES adversariales bit-exactos frente a RDKit, pero no se detallan los casos de fallo.
- Licencia MIT: permite uso comercial con atribucion; se debe citar Swanson et al., Bioinformatics (2024) y respetar las licencias MIT de ADMET-AI y Chemprop.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ramithuh/admet-ai-webgpu
- Upstream ADMET-AI: https://github.com/swansonk14/admet_ai
- Referencia: Swanson et al., Bioinformatics (2024)
