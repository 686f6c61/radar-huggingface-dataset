# vipenl26/anlp-a3-deltanet

## Resumen

`anlp-a3-deltanet` es un modelo de secuencia decoder-only de arquitectura DeltaNet implementado desde cero en PyTorch (sin dependencias de `mamba-ssm` ni `fla`) por el usuario vipenl26. Se trata de un artefacto academico desarrollado para la asignatura ANLP Monsoon 2026, Assignment 3 (Part A), y no de un modelo de proposito general: su tarea consiste en descifrar un cifrado de flujo determinista condicionado por el prefijo del texto plano. Con 4.016.640 parametros, 12 capas y una dimension de modelo de 256, es un modelo muy pequeno orientado a un unico problema de investigacion.

El modelo se entrena como prefix LM sobre la secuencia `[BOS] ciphertext [SEP] plaintext [EOS]`, calculando la perdida unicamente sobre el tramo de texto plano. La ventana de contexto maxima es de 256 tokens y el mejor accuracy de validacion a nivel de token alcanzo 0,8216. El autor advierte explicitamente de que, pese a esa cifra, los modelos de ~4M parametros solo recuperan completos los textos planos que ya aparecen en el conjunto de entrenamiento: ninguno descifra por completo un texto plano no visto.

Su relevancia es, por tanto, didactica y experimental: sirve como referencia reproducible para estudiar arquitecturas de atencion lineal (DeltaNet) en tareas de modelado de secuencias, y como ejemplo de los limites de los modelos pequenos ante tareas que requieren generalizacion real. La licencia MIT y el formato de checkpoint propio facilitan su inspeccion y reutilizacion en docencia o investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeltaNet (decoder-only, atencion lineal) |
| Parametros totales | 4.016.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | checkpoint propio cargado via `part1.hf_utils.load_checkpoint` (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

DeltaNet es una variante de atencion lineal con regla de actualizacion delta, pensada para modelar secuencias con coste lineal en lugar del coste cuadratico de la atencion softmax. En este caso el modelo se implemento desde cero en PyTorch, con 12 capas y `d_model` de 256, y un coste analitico de 2.586.574.840 FLOPs por secuencia de 256 tokens. El entrenamiento usa un esquema de prefix LM: la secuencia de entrada es `[BOS] ciphertext [SEP] plaintext [EOS]` y la perdida se aplica solo al tramo de texto plano, de modo que el modelo aprende a condicionar la generacion del descifrado en el criptograma previo.

Los datos proceden del dataset revisado `data_new` (publicado el 2026-11-11), con pares que cumplen `len(cipher) + len(plain) <= 253`; se usaron 200.000 pares durante 2 epocas con una tasa de aprendizaje de 0,001. La "cipher conditioning" es real: el cifrado es un cifrado de flujo determinista con clave derivada del prefijo del texto plano, y tras eliminar los 18 simbolos nulos de puntuacion el criptograma queda alineado 1:1 con el texto plano. No se mencionan RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Descifrado condicionado: dado un criptograma, genera el texto plano correspondiente mediante decodificacion autorregresiva con prefijo.
- Modelado de secuencias cortas: contexto maximo de 256 tokens, adecuado para pares criptograma/texto plano de hasta 253 tokens combinados.
- Precision alta en los primeros caracteres del descifrado, segun la model card.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el modelo esta entrenado sobre un corpus sintetico de cifrado, no sobre lenguaje natural general.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia de arquitecturas de atencion lineal: el modelo sirve como implementacion de referencia de DeltaNet en PyTorch puro para estudiar su comportamiento en el aula o en un laboratorio.
- Reproduccion de experimentos: permite replicar el pipeline de entrenamiento (prefix LM, dataset `data_new`, 2 epocas) y comparar variantes arquitectonicas bajo las mismas condiciones.
- Analisis de generalizacion: util para estudiar por que un modelo de ~4M parametros memoriza los textos planos de entrenamiento pero no descifra secuencias no vistas, un fenomeno documentado por el autor.
- Pruebas de alineacion criptograma/texto plano: sirve para validar la hipotesis de que eliminar los 18 simbolos nulos de puntuacion produce una correspondencia 1:1.
- Benchmark de eficiencia: con 2.586.574.840 FLOPs por secuencia de 256 tokens, puede usarse como referencia de coste computacional frente a transformers clasicos en tareas sinteticas.
- Base para experimentos de cifrado de flujo: punto de partida para investigar si modelos mayores o con mas datos logran descifrar textos planos no vistos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy de validacion a nivel de token | 0,8216 |
| Parametros | 4.016.640 |
| FLOPs analiticos por secuencia de 256 tokens | 2.586.574.840 |
| Descifrado completo de textos planos no vistos | 0 (segun el autor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4M parametros), trivial en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con CUDA; el ejemplo de la model card usa `device="cuda"`.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o integradas con soporte CUDA.
- Opciones de despliegue: carga mediante `snapshot_download` y `part1.hf_utils.load_checkpoint`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (DeltaNet academico de ~4M parametros para descifrado sintetico).

## Limitaciones y advertencias

- El modelo no descifra textos planos no vistos: solo recupera completos los que aparecen en el conjunto de entrenamiento.
- El accuracy de 0,8216 a nivel de token no implica descifrado correcto de secuencias completas.
- Ventana de contexto muy limitada (256 tokens), insuficiente para textos largos.
- Entrenado sobre un corpus sintetico de cifrado; no es un modelo de lenguaje general ni multilingue.
- No se documentan sesgos, pero tampoco evaluaciones de robustez o seguridad.
- Riesgo de alucinacion alto en cualquier uso fuera de la tarea de descifrado para la que fue entrenado.
- Licencia MIT: permite uso comercial, pero el modelo carece de garantias y de soporte.
- Es un artefacto academico sin mantenimiento previsto; el repositorio ocupa 0,0 GB y no incluye pipeline declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vipenl26/anlp-a3-deltanet
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
