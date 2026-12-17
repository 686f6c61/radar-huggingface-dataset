# tachiwin/tiyat_alpha_arch1-GGUF

## Resumen

Tiyat arch1 alpha es un modelo de lenguaje de tipo transformer decoder-only con arquitectura GPT-2, desarrollado por el usuario tachiwin. Se trata de un modelo pequeño, de aproximadamente 184 millones de parámetros, entrenado con un tokenizador propio (tiyat) de 64.000 tokens basado en BPE byte a byte sin predivisión. Esta ficha corresponde a la versión cuantizada en formato GGUF, pensada para su uso con llama.cpp.

El modelo se publica bajo licencia Apache 2.0 y está orientado a generación de texto multilingüe. Su relevancia es limitada en el contexto actual de modelos fundacionales: se trata de un proyecto experimental o de aprendizaje, con una ventana de contexto muy reducida (918 tokens) y sin resultados de benchmarks publicados. Aun así, su tamaño reducido y su formato GGUF lo hacen adecuado para experimentación local en hardware modesto y para estudiar el flujo completo de conversión a GGUF.

La model card advierte explícitamente de que la comparación de logits frente a JAX/Flax, la evaluación de perplejidad con texto reservado y las pruebas dentro de una app Android están pendientes, por lo que debe considerarse una versión alpha sin validación completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (12 bloques, dimensión 768, 24 cabezas, feed-forward 3072) |
| Parametros totales | 184.065.024 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 918 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones derivadas del maestro F32 local; consultar `manifest.json` del repo) |
| Idiomas soportados | Multilingüe (sin listado explícito de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only estándar de tipo GPT-2: 12 bloques, dimensión de modelo de 768, 24 cabezas de atención y dimensión feed-forward de 3072. El tokenizador es propio, denominado tiyat, con un vocabulario de 64.000 tokens y BPE byte a byte sin predivisión (`tokenizer.ggml.pre = "tiyat"`). El epsilon de LayerNorm es 1e-6. Los tokens especiales son BOS `<|startoftext|>` (id 1), EOS `<|endoftext|>` (id 2) y PAD `<|pad|>` (id 0), con `add_bos_token` desactivado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card indica que los archivos GGUF se generaron con el cuaderno `03_gguf_tiyat.py` del repositorio `tachiwin/tiyat_tutorial`, a partir de la revisión `f9737af3f0838e67013aa71f20b76c5160b8267f` del modelo original `tachiwin/tiyat_alpha_arch1`. La cuantización se deriva del maestro F32 local y el `manifest.json` recoge tamaños, hashes SHA-256 y el estado de las puertas de verificación.

## Capacidades

- Generación de texto autoregresiva en modo decoder-only.
- Soporte multilingüe declarado en los metadatos, aunque sin listado concreto de idiomas.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- No se documenta soporte de agentes.

## Casos de uso

- Experimentación educativa con llama.cpp: el modelo permite recorrer el flujo completo de conversión de pesos a GGUF y ejecución local, útil para aprender el pipeline de cuantización y despliegue.
- Pruebas de integración en aplicaciones Android: la model card menciona pruebas pendientes dentro de una app Android, por lo que el modelo sirve como banco de pruebas para inferencia en dispositivo.
- Generación de texto corto en entornos con recursos muy limitados: con 184 millones de parámetros y cuantización GGUF, puede ejecutarse en CPU o en GPU de gama baja para tareas de completado breve.
- Evaluación de tokenizadores propios: al emplear un tokenizador BPE byte a byte sin predivisión con 64.000 tokens, es útil para comparar comportamiento de tokenización frente a otros esquemas.
- Prototipado de pipelines de generación multilingüe: sirve para validar infraestructura de serving (llama.cpp, endpoints compatibles) antes de migrar a modelos mayores.
- Estudio de perplejidad y validación de conversiones: el propio autor señala evaluaciones pendientes, por lo que el modelo puede emplearse como caso de estudio para reproducir dichas verificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 184 millones de parámetros, en F32 ocuparía aproximadamente 0,7 GB; en cuantizaciones GGUF de 4 bits, del orden de 0,1-0,2 GB (estimación a partir del tamaño de parámetros, no confirmada en la model card).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer, incluidas integradas, y en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); también compatible con endpoints compatibles según los tags.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tiyat arch1 alpha (GGUF) | 184 M | 918 tokens | Apache 2.0 | GGUF | Modelo experimental, sin benchmarks publicados |
| GPT-2 (124 M) | 124 M | 1.024 tokens | MIT | safetensors, GGUF | Referencia histórica de misma escala |
| GPT-2 medium (355 M) | 355 M | 1.024 tokens | MIT | safetensors, GGUF | Misma familia, mayor tamaño |
| Modelos comparables adicionales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Contexto máximo muy reducido (918 tokens), lo que limita tareas que requieran memoria extensa.
- Versión alpha: la comparación de logits frente a JAX/Flax, la evaluación de perplejidad con texto reservado y las pruebas en la app Android están pendientes según la model card.
- Sin benchmarks publicados, por lo que no hay evidencia cuantitativa de calidad.
- Riesgo de alucinación inherente a modelos de lenguaje de esta escala; no se documentan mitigaciones.
- Sesgos conocidos: no disponibles; al no documentarse la composición del dataset de entrenamiento, no es posible evaluar sesgos.
- Idiomas: se declara multilingüe, pero no se especifica qué idiomas ni su calidad.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; no obstante, la falta de validación desaconseja su uso en producción.
- Tokenizador propio con `add_bos_token` desactivado: requiere configuración específica en llama.cpp para evitar comportamientos inesperados.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tachiwin/tiyat_alpha_arch1-GGUF
- Modelo original: https://huggingface.co/tachiwin/tiyat_alpha_arch1
- Repositorio de tutorial y cuaderno de conversión: https://github.com/tachiwin/tiyat_tutorial
