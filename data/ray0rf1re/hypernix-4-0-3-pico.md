# ray0rf1re/hyperNix.4.0.3-pico

## Resumen

hyperNix.4.0.3-pico es un modelo de lenguaje conversacional experimental de 3,53 millones de parametros desarrollado por ray0rf1re y publicado en Hugging Face el 28 de diciembre de 2026. Pertenece a la familia HyperNix0x-V3 (denominada "Tidepool + Keel" en la model card) y se distribuye bajo la libreria propia `hypernix` en formato safetensors con pesos fp32.

El modelo se entrenó en una GPU GTX 1080 durante 399 pasos sobre 42,49 millones de tokens, con una arquitectura transformer de 4 capas, dimension de modelo 192, 4 cabezas de atencion y dimension feed-forward de 704. Su longitud de contexto es de 1.664 tokens y utiliza el formato de chat ChatML con un tokenizador de 6.147 tokens.

Su relevancia es limitada y de caracter experimental: se trata de un modelo extremadamente pequeno (3,53M parametros) pensado como prueba de concepto de la arquitectura HyperNix0x-V3 y del pipeline de entrenamiento, no como un modelo apto para produccion. El autor advierte explicitamente de errores factuales, aritmetica debil y repeticiones, y de la ausencia de ajuste de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (HyperNix0x-V3, "Tidepool + Keel"); d_model=192, layers=4, heads=4, d_ff=704 |
| Parametros totales | 3.530.900 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.664 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE License) |
| Formato de pesos | safetensors (fp32, formato nativo HyperNix) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa con 4 capas, dimension de modelo 192, 4 cabezas de atencion y dimension feed-forward de 704, integrada en la arquitectura propietaria HyperNix0x-V3 que el autor describe como "Tidepool + Keel". No se dispone de detalles adicionales sobre mecanismos de atencion, normalizacion o inicializacion en la informacion proporcionada.

El entrenamiento se realizo en una GTX 1080 con 399 pasos y 42.491.904 tokens, usando el optimizador AdamW y un esquema de learning rate con 100 pasos de warmup, fase de plateau y cosine cooldown durante los ultimos 99 pasos hasta 4e-05. La perdida de validacion paso de 4,1219 a 3,5931 nats/token. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, y el autor confirma que el modelo no ha recibido ajuste de seguridad.

## Capacidades

- Generacion de texto en ingles en formato conversacional ChatML.
- Soporte de conversaciones de un solo turno o multi-turno dentro de la ventana de 1.664 tokens.
- No dispone de capacidad de razonamiento avanzado, codigo, matematicas ni vision mas alla de lo que un modelo de 3,53M parametros puede ofrecer (el autor advierte debilidad aritmetica).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingue limitado: solo ingles.
- Capacidades especiales: ninguna documentada (sin modo thinking, vision ni audio).

## Casos de uso

- Prototipado de pipelines de generacion de texto: util como banco de pruebas para validar integraciones con la libreria `hypernix` y el formato ChatML antes de pasar a modelos mayores.
- Pruebas de infraestructura de inferencia en hardware modesto: con 3,53M parametros en fp32 puede ejecutarse en CPU o en GPUs consumer muy antiguas (incluso la GTX 1080 usada en entrenamiento), lo que lo hace adecuado para experimentar con despliegues ligeros.
- Investigacion sobre tokenizacion y formatos de chat: su tokenizador de 6.147 tokens y el esquema ChatML con tokens de parada 6146 y 6144 permiten estudiar el comportamiento de modelos pequenos con vocabularios reducidos.
- Demostraciones educativas de entrenamiento de LLM: la model card documenta pasos, tokens, learning rate y curva de perdida, lo que facilita reproducir el flujo completo de entrenamiento en clase o en articulos tecnicos.
- Generacion de texto corto y plantillas: puede usarse para completar frases o rellenar plantillas simples en ingles dentro de su contexto de 1.664 tokens, aceptando la baja calidad esperada.
- Evaluacion comparativa de arquitecturas experimentales: sirve como referencia minima para medir mejoras de arquitecturas sucesoras dentro de la familia HyperNix0x.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion durante el entrenamiento: 4,1219 nats/token inicial y 3,5931 nats/token final tras 399 pasos y 42.491.904 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,53M parametros, aproximadamente 14 MB de pesos), con overhead adicional despreciable.
- GPU recomendadas: cualquier GPU desde una GTX 1080 en adelante es sobrada; tambien es viable en CPU.
- Cabe en cualquier GPU consumer, incluidas integradas y modelos muy antiguos.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la unica libreria indicada es `hypernix`, propia del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria; se trata de un modelo experimental con arquitectura propia y no se han publicado benchmarks que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hyperNix.4.0.3-pico | 3.530.900 | 1.664 tokens | MITNC-1.0 | Hugging Face (0 descargas) | Modelo experimental de ray0rf1re |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se encontraron referencias en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo extremadamente pequeno (3,53M parametros): se esperan errores factuales, aritmetica debil y repeticiones, segun advierte el autor.
- No ha recibido ajuste de seguridad; puede generar contenido inapropiado o danino sin filtro.
- Contexto muy limitado de 1.664 tokens, insuficiente para documentos o conversaciones largas.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Sesgos conocidos: no disponibles en la documentacion.
- Licencia MITNC-1.0 (MIT + NO CLAUDE): restringe el uso en productos o herramientas de Claude/Anthropic; revisar el archivo LICENSE antes de cualquier uso comercial.
- Descargas registradas: 0 en el momento de la consulta; no hay evidencia de adopcion ni de pruebas externas.
- No documento soporte para frameworks estandar de inferencia, lo que complica su integracion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4.0.3-pico
- Licencia: https://huggingface.co/ray0rf1re/hyperNix.4.0.3-pico/blob/main/LICENSE
- Formato de chat: https://huggingface.co/ray0rf1re/hyperNix.4.0.3-pico/blob/main/CHAT_FORMAT.md
- Ejemplos: https://huggingface.co/ray0rf1re/hyperNix.4.0.3-pico/tree/main/examples
- Muestra de generacion: https://huggingface.co/ray0rf1re/hyperNix.4.0.3-pico/blob/main/GENERATION_SAMPLE.md
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
