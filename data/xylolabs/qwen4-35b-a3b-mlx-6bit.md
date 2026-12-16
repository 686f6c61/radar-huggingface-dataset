# Xylolabs/Qwen4-35B-A3B-MLX-6bit

## Resumen

Qwen4-35B-A3B-MLX-6bit es una cuantización a 6 bits para Apple Silicon (MLX) del modelo Qwen4-35B-A3B de Qwen, publicada por Xylolabs. Se trata de una conversión de los pesos de texto del modelo original (la versión BF16 en formato Hugging Face Transformers), omitiendo el codificador de visión y el módulo MTP, lo que la hace exclusivamente apta para generación de texto. El objetivo es permitir la ejecución local del modelo en Macs con memoria unificada, reduciendo el tamaño del repositorio a 46,2 GB frente a los 59,35 GB de la variante de 8 bits de la misma familia de cuantizaciones.

El modelo base, Qwen4-35B-A3B, pertenece a la serie Qwen4, una arquitectura híbrida de atención lineal y atención dispersa (sparse attention) con ventana de contexto nativa de hasta 1.000.000 de tokens, diseñada para inferencia eficiente y aplicaciones agénticas de largo horizonte. La variante A3B indica que, de los 35 mil millones de parámetros totales, solo unos 3 mil millones están activos por token (arquitectura MoE), lo que permite inferencia rápida con coste de cómputo reducido.

Esta cuantización es relevante para desarrolladores e investigadores que trabajan con hardware Apple (M4/M5 Max, Mac Studio) y necesitan un equilibrio entre fidelidad al modelo BF16 de referencia y huella de memoria: según las mediciones del propio Xylolabs, la divergencia KL respecto a BF16 es de solo 0,0297 en WikiText-2, con un acuerdo top-1 del 93,21 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (hibrida de atencion lineal y atencion dispersa), solo texto |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (MoE, segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 128K (Mac Studio M5 Max, 128 GB), 256K (Mac Studio M5 Ultra, 256 GB); nativa hasta 1M segun la serie Qwen4 |
| Tipos de cuantizacion | 6 bits (MLX); familia disponible en 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura Qwen4 combina atencion lineal y atencion dispersa para lograr eficiencia en secuencias largas: inferencia mas rapida y una cache de KV drasticamente reducida, lo que habilita ventanas de contexto nativas de 1.000.000 de tokens. Adicionalmente, incorpora embeddings n-gram que mejoran la calidad del modelo sin sobrecoste de computo ni de memoria en aceleradores. El modelo base es un MoE (mixture of experts) con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token. Tambien incluye un codificador de vision y un modulo MTP (multi-token prediction), ambos omitidos en esta cuantizacion de solo texto.

Sobre el entrenamiento del modelo base, la model card original indica que se trata del modelo post-entrenado (post-trained), pero no detalla el numero de tokens ni la composicion del dataset, por lo que esa informacion no esta disponible. La cuantizacion en si no modifica los pesos originales: Xylolabs convirtio los pesos de texto a formato MLX y los cuantizo a 6 bits, verificando la fidelidad mediante divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2, conversaciones (Chat), y un conjunto reservado de coreano, codigo y prosa.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation), heredada del modelo base post-entrenado.
- Razonamiento y completacion de tareas de productividad de largo horizonte (capacidades agenticas destacadas en la serie Qwen4).
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (segun la model card del modelo base).
- Eficiencia de tokens mejorada: menos rondas de interaccion por tarea y razonamiento mas conciso en todos los niveles de esfuerzo.
- Ventana de contexto muy amplia gracias a la arquitectura hibrida de atencion, con huella de cache reducida.
- No incluye capacidades de vision ni prediccion multi-token (MTP), al haberse omitido esos modulos en esta cuantizacion.
- Soporte de tool calling: el servicio oficial Qwen Cloud ofrece herramientas integradas para este modelo, pero no hay informacion en la model card sobre tool calling en la ejecucion local; no disponible.

## Casos de uso

- Asistentes conversacionales locales en Mac: ejecucion autonoma en Mac Studio con 64-256 GB de memoria unificada, sin depender de la nube, ideal para datos sensibles o entornos sin conectividad.
- Agentes de largo horizonte autoalojados: la arquitectura Qwen4 esta optimizada para tareas agenticas sostenidas; con la cache de KV reducida por la atencion hibrida, se pueden mantener sesiones de trabajo largas (hasta 128K-256K tokens en esta configuracion) sin agotar la memoria.
- Generacion y revision de codigo en el flujo de trabajo local: integrable con editores o pipelines locales para desarrollo frontend, scripts y prototipado, beneficiandose de los ~3B de parametros activos que permiten respuestas rapidas por token.
- Procesamiento de documentos largos: resumen, analisis y preguntas sobre documentos extensos gracias a la ventana de contexto amplia y al bajo coste de la atencion dispersa en secuencias largas.
- Investigacion sobre cuantizacion y fidelidad: la publicacion incluye metricas de divergencia KL y acuerdo top-1 frente a BF16 (ademas de variantes 3, 4 y 8 bits), util como referencia para estudios de cuantizacion en MLX.
- Prototipado de productos con inferencia en dispositivo: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin restricciones de licenciamiento, ejecutandose en hardware Apple de gama alta.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) del modelo. Si presenta mediciones de fidelidad de la cuantizacion frente a la referencia BF16, medidas con `mlx-lm`:

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 59,35 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % | 7/7 |
| **Xylolabs MLX-6bit** | 46,17 GB | 0,029675 | 93,21 % | 0,015203 | 0,033112 | 93,65 % | 7/7 |
| Xylolabs MLX-4bit | 34,81 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % | 6/7 |
| Xylolabs MLX-3bit | 27,76 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % | 6/7 |

Para benchmarks del modelo base Qwen4-35B-A3B: no se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 46,2 GB para los pesos (6 bits). Se necesita memoria adicional para la cache de KV y el runtime.
- Compatibilidad segun la propia model card:
  - MacBook Pro / Mac mini (M4/M5 Max) con 48 GB unificados: no cabe.
  - MacBook Pro / Mac Studio (M4/M5 Max) con 64 GB unificados: cabe, pero requiere elevar el limite de memoria de GPU de macOS.
  - Mac Studio M5 Max con 128 GB unificados: contexto hasta 128K.
  - Mac Studio M5 Ultra con 256 GB unificados: contexto hasta 256K.
- No cabe en GPUs consumer tipicas (RTX 4090 con 24 GB): este formato MLX esta orientado exclusivamente a Apple Silicon.
- Despliegue: requiere `mlx >= 0.32.5` y `mlx-lm` con soporte Qwen4 (PR #2140). Ejemplo:

```sh
pip install -U mlx git+https://github.com/ml-explore/mlx-lm.git@refs/pull/2140/head
mlx_lm.generate --model Xylolabs/Qwen4-35B-A3B-MLX-6bit --prompt "Hello"
```

- El modelo base (sin cuantizar) es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion MLX esta pensada para el ecosistema mlx-lm. Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Comparativa con las otras cuantizaciones de la misma familia publicadas por Xylolabs para el mismo modelo base:

| Modelo | Cuantizacion | Tamano | WikiText-2 KL | top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Qwen4-35B-A3B-MLX-8bit | 8 bits | 59,35 GB | 0,026875 | 93,37 % | Apache 2.0 |
| **Qwen4-35B-A3B-MLX-6bit** | 6 bits | 46,17 GB | 0,029675 | 93,21 % | Apache 2.0 |
| Qwen4-35B-A3B-MLX-4bit | 4 bits | 34,81 GB | 0,053613 | 90,36 % | Apache 2.0 |
| Qwen4-35B-A3B-MLX-3bit | 3 bits | 27,76 GB | 0,116015 | 86,54 % | Apache 2.0 |

La variante de 6 bits ofrece un compromiso destacado: pierde solo 0,16 puntos porcentuales de acuerdo top-1 frente a la de 8 bits ocupando 13 GB menos, y supera con claridad a las de 4 y 3 bits en fidelidad. Comparativas con otros modelos MoE de tamano similar de otros fabricantes: no disponible.

## Limitaciones y advertencias

- Solo texto: se han omitido el codificador de vision y el modulo MTP, por lo que no puede procesar imagenes ni usar prediccion multi-token.
- Ecosistema restringido a Apple Silicon: el formato MLX no funciona en GPUs NVIDIA/AMD; para otras plataformas hay que recurrir al modelo base en BF16 u otras cuantizaciones (por ejemplo GGUF, no publicadas por este autor).
- Requisito de memoria elevado: no cabe en Macs de 48 GB y en equipos de 64 GB hay que ajustar el limite de memoria de GPU de macOS, lo que puede afectar a otras cargas de trabajo graficas.
- Contexto limitado por memoria: aunque la arquitectura soporta hasta 1M tokens, en la practica el contexto util depende de la RAM disponible (128K con 128 GB, 256K con 256 GB segun la model card).
- Sesgos y alucinaciones: no se documentan sesgos especificos en la model card; como todo LLM, puede generar contenido incorrecto o alucinado, y las cuantizaciones introducen una pequena desviacion adicional respecto al modelo BF16 (KL 0,0297 en WikiText-2 para esta variante).
- Idiomas: la lista de idiomas soportados no esta disponible en la metadata, aunque las mediciones de fidelidad incluyen un conjunto reservado en coreano, codigo y prosa.
- Licencia: Apache 2.0, sin restricciones conocidas para uso comercial, tanto de la cuantizacion como del modelo base.
- Soporte de software: requiere versiones concretas (`mlx >= 0.32.5` y `mlx-lm` con PR #2140), ya que el soporte de Qwen4 es reciente y puede cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm.git (PR #2140)
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio gestionado Qwen Cloud: https://www.qwencloud.com
- Overview de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks detallados de la cuantizacion: BENCHMARKS.md y accuracy-by-size.csv en el repositorio del modelo
