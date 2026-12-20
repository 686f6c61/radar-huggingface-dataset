# syui/ai-origin

## Resumen

Ai Origin es un modelo de lenguaje muy pequeno (15,7 millones de parametros) entrenado desde cero por el autor syui, sin reutilizar pesos ni tokenizador de terceros. Se trata de un modelo estilo Llama con arquitectura transformer de 8 capas, 384 dimensiones, 6 cabezas de atencion, feed-forward de 1024 y una ventana de contexto de solo 256 tokens. Su tokenizador es un SentencePiece BPE de 4096 tokens entrenado sobre los mismos datos.

El modelo no esta disenado para mantener conversaciones ni para seguir instrucciones: su unica funcion es continuar cuentos cortos en ingles (story continuation). Fue entrenado sobre el dataset TinyStories V2 generado con GPT-4, lo que explica su dominio tematico muy acotado y su vocabulario limitado. Se distribuye como un unico archivo GGUF de 30 MiB en precision F16, pensado para ejecutarse con llama.cpp.

Su relevancia es principalmente didactica y experimental: sirve como ejemplo minimo reproducible de entrenamiento from-scratch y de despliegue via GGUF/llama.cpp, no como modelo de produccion. La licencia MIT permite reutilizarlo y modificarlo sin restricciones practicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama (8 capas, 384 dimensiones, 6 cabezas, FFN 1024) |
| Parametros totales | 15.735.168 (15,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F16 (archivo GGUF de 30 MiB); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de tipo Llama: 8 capas, dimension de modelo de 384, 6 cabezas de atencion y capa feed-forward de 1024. El tokenizador es un SentencePiece BPE de 4096 tokens entrenado sobre el mismo corpus que el modelo, lo que garantiza coherencia entre tokenizacion y datos. La ventana de contexto es de 256 tokens, coherente con la longitud de los cuentos de TinyStories.

El entrenamiento se realizo desde cero (from-scratch) sobre TinyStories V2 (GPT-4), un dataset de cuentos infantiles cortos generados sinteticamente. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles: continuacion de cuentos cortos a partir de un prefijo.
- Dominio acotado: narrativa simple de tipo TinyStories (personajes, acciones basicas, estructura de cuento).
- No soporta conversacion multi-turno ni seguimiento de instrucciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ninguna documentada (sin vision, audio ni modo de razonamiento).

## Casos de uso

- Experimentacion educativa: reproducir un entrenamiento from-scratch y comparar el efecto del tamano del modelo y del dataset en la calidad de la generacion de texto.
- Pruebas de despliegue con llama.cpp: validar pipelines de inferencia GGUF con un modelo de 30 MiB que cabe en cualquier dispositivo, incluidos moviles y Raspberry Pi.
- Generacion de cuentos sinteticos: producir continuaciones cortas de cuentos infantiles en ingles para prototipos de juguetes o aplicaciones didacticas.
- Benchmarking de infraestructura: usar el modelo como carga minima para medir latencia y throughput de servidores de inferencia sin coste de GPU.
- Investigacion sobre tokenizadores: analizar el comportamiento de un SentencePiece BPE de 4096 tokens entrenado en un corpus muy homogeneo.
- Docencia sobre arquitecturas transformer: inspeccionar pesos y configuracion de un modelo Llama de 8 capas para explicar atencion, FFN y embeddings.
- Filtrado o aumento de datos: generar cuentos sinteticos adicionales en el estilo de TinyStories para experimentos de data augmentation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MiB en F16 (archivo de 30 MiB mas overhead de llama.cpp).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer, incluso en GPU integradas, y en dispositivos de borde (Raspberry Pi, moviles).
- Opciones de despliegue: llama.cpp (comando documentado: `llama completion -hf syui/ai-origin -p "Once upon a time" -n 150 -no-cnv`). No consta soporte especifico para vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una generacion muy rapida incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syui/ai-origin | 15,7 M | 256 | From-scratch sobre TinyStories V2 | MIT | GGUF en Hugging Face |
| Modelos TinyStories de referencia (p. ej. roneneldan/TinyStories-1M a 33M) | 1 M a 33 M | ~256 | Entrenados sobre TinyStories | MIT (segun variante) | Hugging Face |
| GPT-2 small | 124 M | 1024 | From-scratch sobre WebText | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y disponibilidad; los modelos TinyStories de referencia se citan como categoria equivalente por tamano y dataset, sin datos de rendimiento verificados en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el entrenamiento exclusivo sobre TinyStories produce un sesgo fuerte hacia vocabulario y estructuras de cuento infantil.
- Riesgo de alucinacion: alto en el sentido de que el modelo no tiene conocimiento factual; genera texto plausible pero sin grounding.
- Limitaciones de contexto: ventana de solo 256 tokens; no admite conversaciones ni documentos largos.
- Limitaciones de idioma: solo ingles; no soporta castellano.
- Restricciones de licencia: MIT, sin restricciones para uso comercial; no obstante, el modelo no es adecuado para produccion.
- Caveats para produccion: no sigue instrucciones, no soporta chat, tool calling ni agentes; el repo figura con 0.0 GB de tamano reportado en el Hub, aunque el archivo GGUF son 30 MiB; la fecha de creacion/actualizacion en el Hub (diciembre de 2026) debe verificarse antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syui/ai-origin
- Dataset TinyStories V2: https://huggingface.co/datasets/roneneldan/TinyStories
- Repositorio llama.cpp (despliegue): https://github.com/ggml-org/llama.cpp
