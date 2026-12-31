# reaperdoesntknow/Discovery

## Resumen

DiscoverLM-70M-Base (publicado en el Hub como `reaperdoesntknow/Discovery`) es un modelo de lenguaje causal de 70,6 millones de parametros desarrollado por el usuario independiente reaperdoesntknow. Su rasgo diferencial es la arquitectura Mixture-of-Attentions (MoA), que sustituye la puntuacion de atencion por producto escalar (Q·Kᵀ) por una distancia de Mahalanobis negativa al cuadrado bajo una metrica diagonal aprendida, con un regularizador que impone la desigualdad triangular sobre tripletas aleatorias muestreadas durante el entrenamiento.

El modelo se ha afinado mediante SFT (TRL) sobre tres conjuntos de datos: `nohurry/Opus-4.6-Reasoning-3000x-filtered` (razonamiento multi-paso), `openbmb/UltraData-Math` (problemas matematicos) y `yahma/alpaca-cleaned` (seguimiento de instrucciones general). Es relevante como experimento de investigacion sobre geometria en atencion: propone que las distancias metricas, con la desigualdad triangular garantizada por construccion, pueden aportar estructura util al mecanismo de atencion en lugar de ser una restriccion impuesta.

Con 69,1M de parametros segun la model card (70,57M segun los metadatos del Hub), vocabulario de 48.000 tokens, 4 bloques MoA y un head de lenguaje tambien basado en mezcla de atenciones, es un modelo pequeno orientado a generacion de texto en ingles, con licencia CC y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA): atencion metrica por distancia de Mahalanobis, BlackHoleRoPE, HyperFFN de 3 ramas y MoA LM head |
| Parametros totales | 70.569.408 (metadatos Hub); 69,1M segun la model card |
| Parametros activos | No es MoE a nivel de parametros; enrutado disperso top-2 por token en las 4 rutas de atencion y en HyperFFN (componentes por bloque: embeddings 24,6M, bloques MoA x4 28,9M, HyperFFN compartido 4,2M, LM head 10,8M, RoPE + norms 0,6M) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, presumiblemente fp32/bf16; no se documentan GGUF ni cuantizaciones INT8/INT4) |
| Idiomas soportados | Ingles (en) |
| Licencia | cc (sin especificar variante exacta en los metadatos) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura MoA organiza cada bloque en cuatro caminos paralelos: convolucion local depthwise, atencion metrica multi-cabeza completa (64 cabezas, espacio de cabeza de 8 dimensiones, escalado diagonal propio, origen de bola aprendible y radio adaptativo para poda dispersa), mezcla de canales con compuertas y atencion metrica multi-query (64 Q). Un router aprendido selecciona los 2 caminos mas relevantes por posicion de token, con compuertas de caracteristicas que escalan la salida de cada rama antes de la mezcla. Las query atienden a las keys mediante distancia de Mahalanobis negativa al cuadrado y los pares fuera de la bola se enmascaran antes del softmax; la desigualdad triangular se refuerza con un regularizador sobre tripletas aleatorias durante el entrenamiento.

BlackHoleRoPE anade perturbaciones de fase aprendidas desde una base de Fourier compacta a la codificacion rotacional, manteniendo rotaciones unitarias de Q/K y aplicando una compuerta de energia acotada a las amplitudes de V en el rango [0,5; 2,0], con modulacion opcional por estado de discrepancia. HyperFFN combina tres ramas (SwiGLU, convolucion causal depthwise separable y cuello de botella low-rank con compuertas) enrutadas top-2 por token. El LM head ejecuta su propia mezcla de atenciones (32 cabezas, head_dim=16) antes de proyectar a los 48.000 logits con pesos atados a los embeddings de entrada. No se documenta el numero de tokens de entrenamiento, la composicion exacta de los datasets ni el uso de RLHF o DPO; unicamente se indica SFT con TRL sobre los tres conjuntos citados.

## Capacidades

- Generacion de texto en ingles con seguimiento de instrucciones gracias al ajuste sobre alpaca-cleaned.
- Razonamiento multi-paso, alineado con el dataset Opus-4.6-Reasoning-3000x-filtered.
- Resolucion de problemas matematicos, dado el entrenamiento sobre UltraData-Math.
- Formato de chat estructurado con tokens especiales integrados en el tokenizador: `|system|`, `|user|`, `|assistant|`, `|think|`, `|reasoning|`, `|bos|`, `|eos|` y `|pad|` para generacion estructurada y trazas de razonamiento.
- Poda dispersa nativa mediante radio adaptativo (ball pruning) y enrutado top-k en atencion y FFN.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Investigacion academica sobre mecanismos de atencion: el modelo sirve como banco de pruebas reproducible (70M parametros, 0,3 GB) para comparar atencion metrica frente a producto escalar en tareas de generacion controladas, dado que la implementacion MoA se distribuye junto con los pesos.
- Generacion de texto en entornos con recursos muy limitados: con 70,6M de parametros cabe en CPU y GPUs de gama baja, lo que permite prototipado local rapido de prompts de chat con los tokens de rol.
- Experimentos de razonamiento con trazas explicitas: los tokens `|think|` y `|reasoning|` permiten generar cadenas de razonamiento estructuradas sobre problemas matematicos tomados de dominios similares a UltraData-Math, utiles para investigar formatos de pensamiento en modelos pequenos.
- Fine-tuning posterior con TRL: al haber sido entrenado con TRL y SFT sobre datasets publicos, puede servir de base para experimentos de ajuste supervisado propios en tareas de dominio especifico en ingles.
- Evaluacion de la desigualdad triangular como sesgo inductivo: el regularizador metrico permite estudiar si la estructura geometrica mejora la generalizacion o la interpretabilidad de los pesos de atencion en tareas de retrieval interno.
- Educacion y demostraciones tecnicas: su tamano (repo de 0,3 GB) y su arquitectura documentada en diagrama permiten explicar en clase o en articulos variantes de atencion sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 70,6M de parametros, en fp32 (4 bytes por parametro) serian aproximadamente 0,28 GB de pesos; en bf16/fp16, unos 0,14 GB; en cuantizacion de 8 bits, unos 0,07 GB, siempre sin contar overhead de activaciones y KV cache, que dependen de la longitud de contexto no documentada.
- GPU recomendadas: el modelo cabe holgadamente en cualquier GPU consumer actual (por ejemplo RTX 3060, RTX 4090) e incluso puede ejecutarse en CPU. No se especifican GPUs de datacenter para entrenamiento.
- Cabe en GPU consumer: si, con margen amplio dado el tamano de pesos.
- Opciones de despliegue: la model card muestra uso via transformers con una clase personalizada `MoAMetricLM` y `MoAMetricConfig` del paquete `MoA`; el Hub indica `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al tratarse de una arquitectura no estandar la cuantizacion GGUF no esta garantizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M-Base (este modelo) | 70,6M | No disponible | Transformer causal con Mixture-of-Attentions, BlackHoleRoPE, HyperFFN | cc | Hub de Hugging Face, 1.364 descargas, 0 likes |
| Modelos causales de ~70-125M tipo GPT-2 small (segunda generacion publica) | ~124M (GPT-2 small) | 1.024 tokens en GPT-2 original | Transformer causal clasico | No disponible en esta ficha para el comparador | Disponible en el Hub |
| TinyLlama-1.1B (comparador de gama pequena con chat) | 1,1B | 2.048 tokens | Transformer causal con RoPE | No disponible en esta ficha para el comparador | Disponible en el Hub |

La comparativa cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este modelo ni datos comparativos en la informacion proporcionada. Frente a los modelos de su gama, su principal diferencia observable es la arquitectura experimental MoA, el formato de chat con tokens de razonamiento y la licencia cc, mientras que los comparadores son arquitecturas estandar con ecosistema de herramientas mas maduro.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre alpaca-cleaned y datasets de razonamiento y matematicas, es esperable un sesgo hacia dominios academicos e instrucciones en ingles, aunque no hay evaluacion publicada.
- Riesgo de alucinacion: alto por diseno en un modelo de 70M sin RLHF ni verificacion factual documentada; no se ha publicado ninguna evaluacion de fidelidad.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, lo que impide asumir ventanas largas.
- Restricciones de licencia: la licencia figura como "cc" sin variante concreta en los metadatos, por lo que las condiciones para uso comercial no estan claras y deben verificarse antes de produccion.
- Caveats para produccion: la arquitectura MoA no es estandar y requiere importar el paquete `MoA` (`MoAMetricLM`, `MoAMetricConfig`) ademas de `transformers`; el soporte de cuantizacion y de servidores de inferencia optimizados (vLLM, TGI, llama.cpp) no esta documentado; el ID del repositorio (`reaperdoesntknow/Discovery`) difiere del nombre usado en los ejemplos de la model card (`reaperdoesntknow/DiscoverLM-70M`), lo que puede causar errores de carga; el modelo tiene 0 likes y una unica version publicada, por lo que no hay evidencia de validacion comunitaria.
- La model card menciona etiquetas think en el tokenizador (tokens especiales de razonamiento); utilizarlas requiere comprobar el comportamiento real del modelo en cada tarea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovery
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de matematicas: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion proporcionada.
