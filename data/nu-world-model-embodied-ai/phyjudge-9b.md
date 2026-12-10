# NU-World-Model-Embodied-AI/phyjudge-9B

## Resumen

PhyJudge-9B es un adaptador PEFT/LoRA sobre el modelo base Qwen3.5-9B, desarrollado por NU-World-Model-Embodied-AI, disenado especificamente para evaluar la plausibilidad fisica de videos generados por IA. A diferencia de un modelo generativo, PhyJudge actua como un juez evaluador: recibe un video y un caption descriptivo, y devuelve una puntuacion de 1 a 5 sobre un criterio concreto, ya sea una dimension general (alineacion semantica, validez temporal fisica o persistencia de objetos) o una de las 13 leyes fisicas observables que cubre.

El modelo aborda un problema creciente en el ecosistema de video generativo: la falta de metricas automaticas fiables para medir si un video sintetico respeta las leyes de la fisica (gravedad, inercia, colisiones, flotabilidad, optica, etc.). PhyJudge se entrena sobre el dataset PhyGround y se distribuye como adaptador LoRA de aproximadamente 174 MB, lo que lo hace ligero de almacenar aunque requiere cargar el modelo base Qwen3.5-9B completo (unos 24 GB en bf16) para inferencia.

Es relevante ahora porque los modelos de generacion de video (world models, simuladores de fisica) proliferan sin un estandar de evaluacion fisica robusto. PhyJudge propone un protocolo reproducible con prompts fijos y pesos publicos con checksums verificables, lo que facilita la comparabilidad entre sistemas. Su licencia Apache 2.0 y su integracion con el pipeline de codigo abierto PhyGround lo convierten en una pieza util para investigadores que necesiten evaluar modelos de video de forma sistematica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B) con adaptador PEFT/LoRA |
| Parametros totales | 9B (modelo base); adaptador LoRA ~174 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia en bf16 documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors); pesos merged en safetensors bf16 |
| Tamano del repo | 0.2 GB |
| Pipeline | video-text-to-text |
| Modelo base | Qwen/Qwen3.5-9B (revision c202236) |
| Dataset de entrenamiento | NU-World-Model-Embodied-AI/phyground |

## Arquitectura y entrenamiento

PhyJudge-9B no es un modelo independiente, sino un adaptador LoRA entrenado sobre Qwen3.5-9B, un transformer multimodal con capacidad de procesamiento de video y texto (pipeline video-text-to-text). El adaptador se entreno con ms-swift (version 4.1.2 documentada para la exportacion) y se guardo con PEFT 0.19.1. Los pesos LoRA ocupan aproximadamente 174 MB y el adaptador se carga sobre el modelo base en bf16.

El entrenamiento se realizo sobre el dataset PhyGround, que contiene pares video-caption anotados con puntuaciones humanas en las dimensiones evaluadas. El modelo aprende a emitir una puntuacion de 1 a 5 por criterio, con un protocolo de prompt fijo definido en `subq+human.yaml`. La inferencia en `infer.py` usa decodificacion determinista con el modo thinking de Qwen3.5 desactivado y muestreo de video a 2 FPS por defecto. El paper (arXiv:2605.10806) emplea un pipeline vLLM separado con temperatura 1.0, por lo que las puntuaciones de una sola llamada a `infer.py` pueden diferir de las del benchmark publicado. Los pesos merged del paper se verifican mediante checksums SHA-256 incluidos en el repositorio.

## Capacidades

- Evaluacion de alineacion semantica (SA) entre un video generado y su prompt descriptivo.
- Evaluacion de validez temporal fisica (PTV) de secuencias de video.
- Evaluacion de persistencia de objetos (existencia, identidad y atributos a lo largo del tiempo).
- Evaluacion de 13 leyes fisicas observables: mecanica de solidos (gravedad, inercia, momento, impenetrabilidad, colision, material), dinamica de fluidos (flotabilidad, desplazamiento, dinamica de flujo, interaccion de frontera, continuidad de fluido) y optica (reflexion, sombra).
- Emision de una puntuacion numerica de 1 a 5 por criterio, en formato JSON estructurado.
- Procesamiento de video y texto conjuntamente (video-text-to-text).
- Capacidad de evaluacion multi-criterio: una evaluacion completa de PhyGround realiza normalmente 5-7 llamadas por video (3 dimensiones generales mas 2-4 leyes asociadas al prompt).
- No soporta generacion de video ni funciona como adaptador de texto generico; es exclusivamente un modelo juez.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible / no documentado.

## Casos de uso

- Evaluacion de modelos de generacion de video: integrar PhyJudge en un pipeline de benchmarking para puntuar automaticamente la plausibilidad fisica de videos sinteticos generados por modelos como Sora, Veo o similares, usando las 13 leyes fisicas como criterios objetivos y reproducibles.
- Control de calidad en produccion de video generativo: antes de publicar un video sintetico, ejecutar las 5-7 llamadas de PhyJudge para detectar violaciones fisicas evidentes (objetos que flotan sin justificacion, colisiones que no responden, sombras incoherentes) y filtrar contenido defectuoso.
- Investigacion en world models y simulacion fisica: comparar la fidelidad fisica de distintos world models entrenados para simulacion, usando las puntuaciones por ley como metrica de ablation y guia para el reentrenamiento.
- Construccion de datasets de preferencia fisica: usar las puntuaciones de PhyJudge como senal de recompensa o filtro para curar datasets de videos fisicamente plausibles destinados a entrenamiento de modelos generativos.
- Auditoria de sesgos fisicos en modelos generativos: analizar systematicamente que leyes fisicas fallan mas en un modelo dado (por ejemplo, si falla mas en fluidos que en optica) para orientar mejoras arquitectonicas o de datos.
- Evaluacion de sistemas de captioning y descripcion de video: usar la dimension SA (alineacion semantica) para medir si un caption generado describe correctamente el contenido visual de un video, con una escala interpretable de 1 a 5.
- Reproducibilidad de benchmarks academicos: emplear el pipeline de GitHub con checksums verificables para reproducir exactamente los numeros del paper y comparar nuevos modelos bajo el mismo protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el paper arXiv:2605.10806 y el repositorio PhyGround para los numeros del benchmark, pero no incluye tablas de resultados en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24 GB de memoria GPU para cargar el modelo base Qwen3.5-9B en bf16, segun la configuracion de los autores. El uso real depende de versiones de software, longitud del video, muestreo de frames y resolucion.
- El adaptador LoRA en si ocupa unos 174 MB; el grueso del consumo corresponde al modelo base.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible, pero 24 GB de VRAM apuntan a GPUs como A100 40GB, H100, L40S o RTX 4090 (24 GB, justo en el limite). No se documenta compatibilidad con GPUs de menor VRAM.
- Cabe en GPU consumer: RTX 4090 (24 GB) posiblemente en el limite; no confirmado en la informacion. Se recomienda reducir `--fps` o `--max-pixels` si hay problemas de memoria, aunque esto puede alterar la puntuacion.
- Opciones de despliegue: `infer.py` standalone con Transformers >= 5.2.0, PEFT >= 0.19.1, qwen-vl-utils >= 0.0.14 y decord. Para reproducir el benchmark del paper se usa un pipeline vLLM con pesos merged (`scripts/score_videos.sh`). La exportacion de pesos merged se hace con ms-swift (`swift export`) en bf16.
- Latencia y throughput: no disponible. Cada video requiere 5-7 llamadas al modelo en una evaluacion completa de PhyGround.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyJudge-9B | 9B (base) + LoRA | no disponible | Evaluacion de plausibilidad fisica de video | apache-2.0 | Hugging Face, GitHub, paper |
| Qwen3.5-9B (base) | 9B | no disponible | Video-text-to-text generico | no disponible en la informacion | Hugging Face |
| Otros jueces de video fisico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables especificos de evaluacion de fisica en video en la informacion proporcionada. La comparativa directa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Es un modelo exclusivamente evaluador: no genera video ni texto creativo, y no funciona como adaptador de texto generico.
- Solo soporta ingles; no hay soporte multilingue documentado.
- Las puntuaciones de una sola llamada a `infer.py` (decodificacion determinista, 2 FPS) pueden diferir de los numeros del paper, que usan vLLM con temperatura 1.0. Para reproducir el benchmark hay que usar el pipeline de GitHub.
- Modificar los criterios con `--criteria` rompe la comparabilidad con el protocolo publicado.
- El uso de memoria depende de la longitud del video, el muestreo de frames y la resolucion; reducir `--fps` o `--max-pixels` puede cambiar la puntuacion.
- La exportacion de pesos merged requiere `--torch_dtype bfloat16`; sin este flag, ms-swift puede caer a float32 y los checksums no coinciden.
- Riesgo de alucinacion en las puntuaciones: al ser un modelo de lenguaje emitiendo juicios numericos, puede producir scores inconsistentes o no calibrados en videos fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre PhyGround (dataset especifico), puede tener sesgos hacia los tipos de escenas y objetos presentes en ese dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no debe asumirse que las tiene.
- El repositorio no incluye el `args.json` de ms-swift, lo que puede afectar a la reproducibilidad exacta de los pesos merged.

## Enlaces

- Hugging Face: https://huggingface.co/NU-World-Model-Embodied-AI/phyjudge-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://arxiv.org/abs/2605.10806
- Pagina del proyecto: https://phyground.github.io/
- Codigo de evaluacion (GitHub): https://github.com/NU-World-Model-Embodied-AI/PhyGround
- Dataset PhyGround: https://huggingface.co/datasets/NU-World-Model-Embodied-AI/phyground
