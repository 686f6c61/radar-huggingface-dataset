# TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt

## Resumen
Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt es un empaquetado cuantizado en NVFP4 del modelo Huihui-Qwen4-35B-A3B-abliterated-CJKGate, publicado por el usuario TraceofLight. Se trata de una variante del modelo Qwen4-35B-A3B de Alibaba (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos) a la que se le ha aplicado una eliminacion de rechazos (abliteration) por parte de huihui-ai y, posteriormente, una compuerta de penalizacion sobre la capa de salida para reducir la mezcla de idiomas en respuestas en coreano, japones y chino.

El modelo resuelve un problema concreto y muy practico: la fuga de caracteres de otros sistemas de escritura (Hangul en respuestas japonesas, kana en respuestas coreanas, han exclusivo chino en contextos no chinos) que afecta a muchos modelos multilingues. La solucion es un termino lineal de rango 3 que se pliega dentro de `lm_head` y, por tanto, no anade coste de inferencia.

El pack esta pensado para el motor Basalt v0.7.3 y combina cuantizacion NVFP4 con GPTQ para los expertos, INT8 para capas densas y cabecera de salida, FP8 para las hyper-connections y Q8_0 para las PLE. Incluye decodificacion especulativa con un draft DFlash2 y MTP. Es relevante para quienes despliegan modelos Qwen4 abliterados en entornos con GPU Blackwell y necesitan respuestas limpias en CJK sin renunciar a la velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con hyper-connections |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos, GPTQ calibrado), INT8 (capas densas y lm_head), FP8 (hyper-connection), Q8_0 (PLE) |
| Idiomas soportados | coreano, japones, chino, ingles (la compuerta CJK solo actua en ko/ja/zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`, 41,55 GiB); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, derivado de Qwen4-35B-A3B. Sobre esa base, huihui-ai aplico abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) para producir una variante sin censura. TraceofLight anade despues una modificacion de la capa de salida: `lm_head.weight` se construye en dos pasos, se suma en FP32 y se redondea una sola vez a BF16 (error relativo del 0,17%).

El primer paso toma como base la release v3.2 de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA. El segundo anade una compuerta CJK de rango 3 ajustada por el autor, aplicada como un termino matricial adicional sobre la LoRA. La formula es Δlogit(t) = −Σ (d_l · h) · p[l, class(t)] para l en {ko, ja, zh}, donde h es el estado oculto final, d_l es una direccion que puntua la probabilidad de que la respuesta este en el idioma l, class(t) es la clase de escritura del token (Hangul, Kana, Han, Han exclusivo chino, Latin subdividido por forma) y p es una tabla de penalizaciones por idioma y clase. Las penalizaciones nunca son negativas: la compuerta solo baja logits y deja intactos los tokens en escritura nativa del idioma objetivo. Al ser lineal en h, el termino se pliega en `lm_head` sin coste adicional en inferencia. La compuerta se ajusto sobre contextos en coreano, japones y chino; el ingles no es objetivo.

El empaquetado NVFP4 usa GPTQ calibrado con las estadisticas de activacion propias de huihui. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y razonamiento en cuatro idiomas: coreano, japones, chino e ingles.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base multimodal.
- Respuestas en CJK con menor fuga de caracteres entre sistemas de escritura gracias a la compuerta de salida.
- Modo abliterado: sin rechazos por contenido, orientado a usos sin restricciones de seguridad.
- Decodificacion especulativa integrada (draft DFlash2 + MTP) para acelerar la generacion.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades de vision: el pipeline es image-text-to-text, pero no se detallan tareas concretas (OCR, VQA, etc.) en la informacion disponible.

## Casos de uso
- Atencion al cliente en coreano, japones y chino: la compuerta CJK evita que aparezcan caracteres de otro sistema de escritura en la respuesta, lo que reduce correcciones manuales y mejora la percepcion de calidad en produccion.
- Localizacion de contenido: traduccion y redaccion en ko/ja/zh con menos contaminacion cruzada de escrituras, util para equipos que publican el mismo texto en varios mercados asiaticos.
- Generacion de codigo y documentacion tecnica: el modelo base Qwen4 tiene buen rendimiento en codigo; el pack permite desplegarlo cuantizado en NVFP4 para asistentes de programacion internos.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y resumir informacion de capturas, formularios o PDFs renderizados en entornos CJK.
- Despliegue en GPU Blackwell: el formato NVFP4 y el motor Basalt estan pensados para hardware de ultima generacion, lo que permite servir el modelo con menor huella de VRAM que en BF16.
- Investigacion sobre abliteration y control de idioma: el diseno de la compuerta de rango 3 es un caso de estudio reproducible para quienes trabajan en steering de capas de salida.
- Chat multilingue sin filtros: para entornos de investigacion que necesitan un modelo sin rechazos y con control fino del idioma de respuesta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el archivo pesa 41,55 GiB, por lo que se necesita al menos 48 GB de VRAM para cargarlo completo; con overhead del motor y cache KV, se recomienda 64 GB o mas.
- GPU recomendadas: Blackwell (B200, RTX 5090, RTX PRO 6000) por el soporte nativo de NVFP4; no se garantiza funcionamiento en arquitecturas anteriores sin conversion.
- Cabe en consumer GPU: solo en modelos con 48 GB o mas (RTX 5090 de 32 GB no es suficiente para el pack completo; requeriria offload o una cuantizacion adicional).
- Opciones de despliegue: motor Basalt v0.7.3 (unico soportado por el formato `.basalt`); no se distribuyen GGUF ni safetensors en este repo, por lo que vLLM, llama.cpp, Ollama o TGI no son aplicables directamente.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFlash2 y MTP deberia reducir la latencia frente a decodificacion autoregresiva estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (CJKGate NVFP4 Basalt) | 35B totales / 3B activos | no disponible | NVFP4 + INT8 + FP8 + Q8_0 | Apache-2.0 | Solo formato Basalt |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | BF16 (original) | Apache-2.0 | Safetensors en HF |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Safetensors en HF |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | 35B totales / 3B activos | no disponible | LoRA sobre base | Apache-2.0 | LoRA en HF |

No se dispone de datos de rendimiento comparado (benchmarks) para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias
- La compuerta CJK solo se ajusto para coreano, japones y chino; las respuestas en ingles no se ven afectadas y pueden seguir mostrando mezcla de idiomas si el prompt lo induce.
- El modelo es abliterado: no aplica rechazos de seguridad, lo que implica riesgo de generar contenido danino, sesgado o ilegal sin filtro. No apto para produccion orientada al publico sin moderacion externa.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion NVFP4 puede introducir degradacion adicional en tareas de precision (matematicas, codigo) respecto al BF16 original.
- El formato `.basalt` solo es compatible con el motor Basalt v0.7.3; no hay conversion a GGUF ni safetensors en este repo, lo que limita la portabilidad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.
- No se especifica la longitud de contexto soportada; no asumir la del modelo base sin verificacion.
- Uso comercial permitido por Apache-2.0, pero la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo recae en el desplegador.
- El ajuste de la compuerta se hizo con estadisticas de activacion propias del autor; no hay evaluacion independiente publicada de su eficacia.

## Enlaces
- Hugging Face: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- README en coreano: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate-NVFP4-Basalt/blob/main/README.ko.md
