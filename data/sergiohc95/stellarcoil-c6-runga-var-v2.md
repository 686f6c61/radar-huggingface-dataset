# SergioHC95/stellarcoil-c6-runga-var-v2

## Resumen

SergioHC95/stellarcoil-c6-runga-var-v2 es un generador de bobinas para reactores de fusión tipo stellarator publicado en Hugging Face por el usuario SergioHC95. Se distribuye como un grafo ONNX en FP32 puro, con un tamaño de 5,04 MiB, y está entrenado para resolver el problema de optimización de bobinas sobre los conjuntos de datos proxima-fusion/coilstellaration y proxima-fusion/constellaration. El modelo soporta dos pistas de ejecución, fixed_shape y variable_shape, que cubren las 17 celdas oficiales (NFP, Nc).

La versión v2 se presenta como un entrenamiento estrictamente clean-room, es decir, sin exposición a los límites de evaluación de proxima-fusion/coilstellaration durante el entrenamiento, el ajuste, la calibración o la selección del modelo. La arquitectura es una red de enrutamiento por tablas dispersas con mix=none y src_v11, de 320 unidades de anchura y 52 nodos en el grafo ONNX. La relevancia actual reside en que se publica junto a una certificación de compliance y a métricas reproducibles de latencia y precisión sobre el conjunto de validación VAR de 7.951 muestras.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de enrutamiento por tablas dispersas (mix=none + src_v11), grafo ONNX de 52 nodos |
| Parametros totales | No disponible (el modelo se describe por anchura 320 y 52 nodos, no por número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 puro (0 operaciones INT8, 0 nodos Constant) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (FP32); tamaño del repositorio 0,0 GB, fichero ONNX de 5,04 MiB (5.288.345 bytes) |

## Arquitectura y entrenamiento

El modelo es un generador de bobinas para stellarators implementado como un único grafo ONNX en FP32 puro. La arquitectura descrita en la model card es una red de enrutamiento por tablas dispersas con configuración mix=none y src_v11, de 320 unidades de anchura y 52 nodos totales, sin nodos Constant ni operaciones INT8. Dispone de dos pistas, fixed_shape y variable_shape, que cubren las 17 celdas oficiales (NFP, Nc).

El entrenamiento se realizó con datos de la partición train de proxima-fusion/coilstellaration y sobre los límites libres de fugas de proxima-fusion/constellaration, con la restricción no_eval_training: true. Es decir, no hubo exposición a la partición eval durante el entrenamiento, el ajuste, la calibración ni la selección del modelo. No se han publicado detalles sobre volumen de datos, composición del dataset, número de tokens ni uso de técnicas de RLHF o DPO.

## Capacidades

- Generación de geometrías de bobinas para stellarators en dos modos: fixed_shape y variable_shape.
- Cobertura de las 17 celdas oficiales (NFP, Nc) del conjunto de referencia.
- Ejecución de un solo paso (single-pass) sobre el grafo ONNX.
- Inferencia en FP32 puro sin operaciones cuantizadas, lo que favorece la reproducibilidad numérica.
- Certificación clean-room verificable mediante hash SHA-256 y metadatos del repositorio.
- Latencia baja medida en x86_64 2T en configuración AB/BA.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Optimización de bobinas en diseño conceptual de stellarators: el modelo genera candidatos de bobina para las 17 celdas (NFP, Nc) en modo fixed_shape o variable_shape, lo que permite al grupo de diseño obtener geometrías iniciales de forma rápida antes de pasar a optimizadores de mayor coste.
- Evaluación comparativa de pipelines de optimización: al ofrecer una pista variable_shape, el modelo sirve como referencia de mínima latencia frente a métodos de búsqueda iterativa como coillean, cuyo tiempo de referencia citado es de 0,205 ms frente a los 0,165–0,179 ms del modelo.
- Integración en cadenas de simulación: el formato ONNX y la ausencia de operaciones INT8 simplifican la portabilidad entre entornos (por ejemplo, desde un script de Python hasta un bucle de simulación en C++ con ONNX Runtime), manteniendo consistencia numérica.
- Reproducibilidad en estudios científicos: el hash SHA-256 y los metadatos de compliance permiten certificar que un experimento concreto utilizó exactamente el artefacto publicado, lo que es útil para publicaciones revisadas por pares.
- Exploración de regiones de parámetros en modo variable_shape: el modelo puede emplearse para barrer configuraciones de bobina dentro de los límites del conjunto VAR de validación (7.951 muestras) y priorizar candidatos.
- Benchmarking de latencia en entornos restringidos: con 5,04 MiB y FP32 puro, se puede ejecutar en CPU de 2 hilos con latencias sub-milisegundo, lo que permite experimentos de barrido en máquinas sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto Tier-2 Verbatim DESC (desc-opt==0.17.1, n=7.951 muestras de validación VAR mantenidas fuera del entrenamiento):

| Subconjunto | Strict | Mean |
|---|---|---|
| All | 0.6648 | 0.8730 |
| Tight | 0.3705 | 0.7341 |
| Medium | 0.6475 | 0.8868 |
| Loose | 0.9635 | 0.9931 |

Latencia en x86_64 con 2 hilos (protocolo AB/BA):

| Medición | Valor |
|---|---|
| Latencia proyectada HF | 0,179 ms |
| Re-timing independiente (6 rondas) | 0,165 ms |
| Referencia coillean | 0,205 ms |
| Diferencia frente a coillean | -19,5% |

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explícita; el artefacto ONNX ocupa 5,04 MiB en FP32 puro, por lo que cabe holgadamente en memoria de cualquier GPU moderna y en CPU.
- GPU recomendadas: no se especifican; por tamaño del grafo cualquier GPU consumer es suficiente.
- Cabe en GPU consumer actuales (RTX 3060, RTX 4060, RTX 4090) y en Apple Silicon, siempre que el runtime ONNX soporte el grafo.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia: 0,179 ms en proyección HF sobre x86_64 con 2 hilos; 0,165 ms en re-timing independiente. Throughput no disponible.
- El repositorio ocupa 0,0 GB en Hugging Face según los metadatos, aunque el artefacto citado es de 5,04 MiB.

## Comparativa con modelos similares

| Modelo | Tamaño | Arquitectura / formato | Licencia | Rendimiento citado |
|---|---|---|---|---|
| SergioHC95/stellarcoil-c6-runga-var-v2 | 5,04 MiB (ONNX FP32) | Enrutamiento por tablas dispersas, 320 anchura, 52 nodos | Apache-2.0 | Latencia 0,179 ms (proyección HF) / 0,165 ms (re-timing); strict 0,6648 / mean 0,8730 en conjunto VAR (n=7.951) |
| coillean | No disponible | No disponible | No disponible | Latencia 0,205 ms (referencia citada en la model card) |

No se dispone de información adicional sobre otros modelos comparables de optimización de bobinas para stellarators dentro de la información proporcionada.

## Limitaciones y advertencias

- El alcance queda restringido a las 17 celdas oficiales (NFP, Nc) de los conjuntos proxima-fusion/coilstellaration y proxima-fusion/constellaration; no se documenta generalización fuera de esas celdas.
- La métrica strict en el subconjunto Tight es 0,3705, notablemente inferior a la del subconjunto Loose (0,9635), lo que indica precisión limitada en configuraciones exigentes.
- No se publican datos sobre sesgos, idiomas ni comportamiento fuera del dominio de optimización de bobinas.
- El artefacto se distribuye como ONNX FP32 puro; no hay versiones cuantizadas oficiales, por lo que el despliegue en entornos con limitaciones de memoria deberá asumir la conversión manual.
- La certificación clean-room depende de los metadatos declarados por el autor (no_eval_training: true y el hash SHA-256); el usuario debería verificar el hash para confirmar la integridad.
- No se documenta latencia en GPU ni throughput, por lo que las cifras de rendimiento proceden únicamente de mediciones en CPU x86_64.
- Con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia pública de adopción ni revisión independiente más allá del re-timing citado en la propia model card.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (proxima-fusion/coilstellaration y proxima-fusion/constellaration) para uso derivado.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-c6-runga-var-v2
- Dataset citado: proxima-fusion/coilstellaration
- Dataset citado: proxima-fusion/constellaration
- Repositorio de evaluación referenciado: desc-opt==0.17.1 (no se proporciona URL en la información disponible)
