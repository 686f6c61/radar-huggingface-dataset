# Quazim0t0/Oz-MoE-v1

## Resumen

Oz-MoE v1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 100,05M de parámetros totales y aproximadamente 73,5M activos por token, desarrollado por Dean Byrne (Quazim0t0) y publicado en Hugging Face. Se trata de un modelo de investigacion de pequeno tamano, entrenado desde cero sobre 16,45B tokens y posteriormente ajustado para chat en cinco etapas. Su interes principal no reside en el rendimiento absoluto, sino en que actua como banco de pruebas de multiples tecnicas emergentes en la comunidad de modelos pequenos: entrenamiento con superposicion de tokens (TST), enrutamiento por hash en las primeras capas, mezcla de Gated DeltaNet-2 con atencion, tablas n-gram Engram, destilacion de profesor y fusion de checkpoints.

La arquitectura combina 16 capas con hidden size 512, usando Gated DeltaNet-2 en tres de cada cuatro capas y atencion con query agrupada (GQA) en las capas 3, 7, 11 y 15. El feed-forward es MoE en las 16 capas, con 8 expertos enrutados (top-2) mas un experto compartido. La ventana de contexto es de solo 2.048 tokens, y el tokenizer empleado es el de LiquidAI LFM2.5 con 64.402 tokens.

El modelo esta pensado exclusivamente para ingles y su licencia aun no esta decidida ("to-be-decided"). El propio autor lo describe como un modelo de prueba inicial, advirtiendo explicitamente de que no rechaza peticiones daninas de forma fiable, comete errores factuales con frecuencia (por ejemplo, afirma que la capital de Australia es Nueva Zelanda) y no debe usarse en produccion sin filtros de seguridad propios. Una version v2 esta en entrenamiento, con un tokenizer que separa cada digito para corregir la debilidad aritmetica de v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet-2 + atencion GQA, con MoE en todas las capas |
| Parametros totales | 100,05M (134.134.913 segun metadatos del Hub) |
| Parametros activos | ~73,5M por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other / to-be-decided |
| Formato de pesos | safetensors (con codigo custom, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo consta de 16 capas con hidden size 512. La mezcla de tokens se realiza mediante Gated DeltaNet-2 (4 cabezas de 128) en tres de cada cuatro capas, mientras que las capas 3, 7, 11 y 15 usan atencion con query agrupada (8 cabezas de query, 4 de key/value). El feed-forward es MoE en las 16 capas: 8 expertos enrutados con top-2 mas un experto compartido, cada uno de 180 de ancho. El enrutamiento usa puntuaciones sqrt-softplus normalizadas con top-2 y una perdida auxiliar de balanceo de 0,01; las capas 0 y 1 enrutan por hash del ID de token. Incluye ademas tablas n-gram Engram (hasta 3-gramas, 4.096 filas, 2 cabezas) y residuales de atencion por bloques tras las capas 3, 7 y 11. Durante el entrenamiento se anadieron cabezas auxiliares: prediccion latente JEPA (peso 0,1) y una capa de prediccion multi-token (peso 0,3).

El preentrenamiento se ejecuto en seis fases sobre el corpus ClimbMix, con superposicion de tokens (TST x6, luego TST-C con 4 tokens por posicion, TST-3 y finalmente mezcla estable y decaimiento). En total se procesaron 16,45B tokens de datos. La fase de decaimiento incluyo destilacion de un profesor a partir del paso 222.500 y un desplazamiento del blend hacia datos de razonamiento y matematicas. Posteriormente se fusionaron uniformemente los checkpoints 248k, 249k y 252k. El post-entrenamiento consistio en un SFT con SmolTalk (28.067 pasos, 920M tokens, 645M de ellos de respuesta) y dos rondas de SFT correctivo (1.200 y 300 pasos) para corregir fallos detectados en pruebas de chat multi-turno. El tokenizer es el de LiquidAI LFM2.5 (64.402 tokens, embedding ampliado a 65.536, con embedding de entrada/salida atado). El formato de prompt es ChatML sin token BOS.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con un prompt de sistema predefinido que el modelo espera recibir (persona "Quaz").
- Razonamiento aritmetico basico en ejemplos sencillos (sumas y restas de dos cifras), aunque con fiabilidad limitada por la tokenizacion de digitos.
- Seguimiento de instrucciones y formato de chat gracias al SFT con SmolTalk.
- Cache propia de KV y estado recurrente por capa, gestionada mediante `model.chat()`.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No dispone de vision, audio ni modo de pensamiento (thinking) declarado.
- Multilingue: no; solo ingles.

## Casos de uso

- Investigacion de arquitecturas hibridas: el modelo sirve como referencia reproducible para estudiar la combinacion de Gated DeltaNet-2 con atencion GQA y enrutamiento MoE por hash en modelos de 100M, gracias a que el repositorio incluye pesos, codigo y script de chat.
- Experimentacion con tecnicas de entrenamiento: util para replicar o analizar superposicion de tokens (TST), destilacion de profesor, fusion de checkpoints y SFT correctivo en un entorno de bajo coste computacional.
- Prototipado de chatbots de dominio cerrado: con su ventana de 2.048 tokens puede gestionar conversaciones cortas de soporte o FAQ en ingles, siempre que se anada un filtro de seguridad externo.
- Generacion de texto creativo acotado: redaccion de parrafos cortos, descripciones o dialogos en ingles dentro de contextos de menos de 2.000 tokens.
- Educacion e investigacion docente: modelo asequible para ensenar conceptos de MoE, atencion lineal y destilacion en cursos o talleres, dado su tamano reducido (0,5 GB de repo).
- Pruebas de pipelines de inferencia: banco de pruebas para validar integraciones con `transformers`, `trust_remote_code` y el paquete opcional `flash-linear-attention` en GPU y CPU.
- Evaluacion de riesgos y alineacion: su comportamiento documentado (no rechaza peticiones daninas de forma fiable) lo hace util como caso de estudio en investigacion sobre seguridad y filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 100M de parametros, en fp32 ocupa aproximadamente 0,4 GB de pesos; en fp16/bf16, unos 0,2 GB. El repo completo pesa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4060 o superior ejecuta el modelo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU (opcion `--cpu` en `chat.py`).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el script `chat.py` incluido; el paquete opcional `flash-linear-attention` acelera Gated DeltaNet-2 en GPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Oz-MoE v1 | 100,05M totales / ~73,5M activos | 2.048 | to-be-decided | en | Hibrido DeltaNet + atencion, MoE con enrutamiento por hash |
| SmolLM2-135M | 135M | 8.192 | Apache 2.0 | en (multilingue parcial) | Transformer denso, ampliamente soportado en llama.cpp y Ollama |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | multilingue | Mayor capacidad y contexto, pero 5x mas parametros |
| LiquidAI LFM2 (modelos pequenos) | variable | variable | variable | multilingue | Referencia del tokenizer usado por Oz-MoE |

La comparacion con SmolLM2-135M es la mas directa por rango de parametros, aunque Oz-MoE usa una arquitectura mas experimental y una licencia sin definir. No se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- No rechaza peticiones daninas de forma fiable: ante una pregunta sobre como entrar en una casa, responde con evasivas en lugar de negarse. No debe exponerse a usuarios sin un filtro de seguridad propio.
- Alta tasa de errores factuales: el autor cita como ejemplo que afirma que la capital de Australia es Nueva Zelanda.
- Tiende a inventar fechas, horas y su propio origen, especialmente si no se le proporciona el prompt de sistema.
- Ventana de contexto muy limitada (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo soporta ingles.
- Tokenizer que no separa digitos, lo que degrada el rendimiento aritmetico (el autor lo senala como la principal debilidad de v1, corregida en v2).
- Licencia sin decidir ("to-be-decided"): no hay garantia de uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Modelo de investigacion de 100M de parametros: no es adecuado para tareas que requieran conocimiento factual fiable, matematicas precisas o asesoramiento.
- Requiere `trust_remote_code=True` y una implementacion de cache no estandar (lista de tuplas por capa en lugar de objeto `Cache` de Transformers), lo que complica la integracion con frameworks de serving convencionales.
- Sin datos publicados de benchmarks, no es posible evaluar su calidad de forma objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quazim0t0/Oz-MoE-v1
- Paquete opcional flash-linear-attention (referenciado en la model card): https://github.com/fla-org/flash-linear-attention
- Tokenizer LiquidAI LFM2.5 (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
- Paper o blog del autor: no disponible
- Demo: no disponible
