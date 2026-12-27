# Xylolabs/Qwen2.5-3B-Instruct-DEEPX

## Resumen

Qwen2.5-3B-Instruct-DEEPX es una compilación de grafos DXNN de 8 bits de Qwen2.5-3B-Instruct, el modelo instructivo de 3.000 millones de parámetros de Qwen (Alibaba Cloud), adaptada por Xylolabs para ejecutarse parcialmente sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero, sino una cuantización y empaquetado específico para hardware de borde con acelerador NPU.

La relevancia técnica radica en su enfoque híbrido: los 134 grafos DXNN permanecen residentes en 2,90 GiB de DRAM de la NPU, mientras que la CPU anfitriona calcula los embeddings, las normalizaciones, la atención, el muestreo y, en las capas 1 a 7, las 8 entradas `down` más grandes de cada token. Con este reparto se obtiene una decodificación de 11,5 tok/s (87,0 ms/token) sobre una DX-M1 M.2, muy superior a lo que sería viable en CPU pura para un modelo de 3B.

El repositorio, actualizado el 24 de diciembre de 2026 con una corrección que redujo la divergencia KL en WikiText-2 de 0,0337 a 0,0017, ocupa 5,4 GB (2,3 GB corresponden al paquete del anfitrión). Hereda la licencia Qwen Research License y no está afiliado ni respaldado por DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, bias QKV y embeddings atados; 36 capas, GQA con 16 cabezas Q y 2 KV |
| Parametros totales | 3,09B (2,77B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base; la tabla RoPE del pack cubre 4.096 posiciones; generación hasta 8.192 tokens |
| Tipos de cuantizacion | 8 bits (grafos DXNN); el paquete del anfitrion conserva componentes en precision nativa salvo norma/atencion segun reparto híbrido |
| Idiomas soportados | Segun el modelo base: mas de 29 (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, etc.); el autor no publica lista propia |
| Licencia | Qwen Research License (licencia "other" en el repo) |
| Formato de pesos | DXNN (grafos compilados para DX-M1) + pack del anfitrion (tokenizer.json, pesos de host) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-3B-Instruct, un transformer causal denso de 3,09B parámetros (2,77B excluyendo embeddings) con 36 capas, RoPE, SwiGLU, RMSNorm, atención con sesgo en proyecciones QKV, GQA (16 cabezas Q, 2 cabezas KV) y embeddings atados. Se entrenó en dos fases (pre-entrenamiento y post-entrenamiento) con modelos expertos especializados en código y matemáticas, tal como describe la documentación de Qwen2.5.

Sobre esa base, Xylolabs aplica cuantización de 8 bits y compilación a DXNN (formato del compilador de DEEPX) para la NPU DX-M1. El reparto de cómputo es híbrido: la NPU ejecuta los 134 grafos compilados, mientras que la CPU calcula los embeddings, las normativas (norms), la atención completa, el muestreo y, en las capas 1 a 7, las 8 entradas `down` de mayor magnitud por token. En las capas 8 en adelante, el cálculo `down` queda íntegramente en la NPU. El autor no publica detalles adicionales de datos de entrenamiento ni del proceso de cuantización (calibración, algoritmos concretos).

## Capacidades

- Generación de texto en más de 29 idiomas (según el modelo base: inglés, chino, español, francés, alemán, japonés, coreano, árabe, etc.).
- Razonamiento y matemáticas con mejoras significativas respecto a Qwen2.
- Generación de código y soporte para instrucciones de programación.
- Comprensión de datos estructurados (tablas) y generación de salidas JSON.
- Seguimiento de instrucciones y generación de textos largos (más de 8K tokens).
- Multiturno con plantilla de chat tipo ChatML (`<|im_start|>system ... <|im_end|>`).
- Capacidad multilingüe y resistencia a variaciones de system prompts.
- No dispone de capacidades multimodales (no visión ni audio) en este paquete.
- Ejecución parcial en NPU DX-M1 (grafos DXNN residentes en DRAM de NPU) con soporte de runtime dx-open-runtime v0.7.2.

## Casos de uso

- Asistencia conversacional en dispositivos de borde: el modelo se ejecuta sobre una NPU DX-M1 M.2 en un mini-PC (Ryzen 5 9600X en los benchmarks del autor), gestionando conversaciones multiturno con contexto de hasta 4.096 posiciones según la tabla RoPE del pack; útil cuando no hay GPU ni nube disponible.
- Generación de respuestas en asistentes de vehículo o kiosko: el modelo responde en menos de 100 ms por token decodificado (11,5 tok/s), lo que permite interfaces conversacionales locales sin depender de la red.
- Procesamiento de documentos con salida estructurada: el modelo genera JSON y comprende tablas, adecuado para extraer campos de formularios o facturas en un pipeline local con CPU + NPU.
- Soporte de código en entornos air-gapped: al ser un modelo local de 3B con capacidad de programación, se puede usar en IDE sin enviar código a servicios externos, siempre que el hardware tenga una DX-M1 disponible.
- Clasificación y resumen de textos multilingües en producción: con 29 idiomas y ventana de 4.096 posiciones en el pack compilado, se puede resumir o categorizar correos y tickets en Español, inglés o francés dentro de un entorno local.
- Prototipado de agentes de borde: aunque el autor no detalla soporte nativo de tool calling en este paquete específico, el modelo base Qwen2.5-Instruct lo soporta; el uso en agentes está condicionado a que el runtime dx-open-runtime exponga dicha función (no documentado en la información disponible).

## Benchmarks y rendimiento

Datos publicados por el autor (DX-M1 M.2, Ryzen 5 9600X):

| Metrica | Valor |
|---|---|
| Decodificacion | 11,5 tok/s (87,0 ms/tok) |
| Primer token (prompt de 128 tokens) | 10,1 s |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0017 / 98,0 % |
| Chat KL / top-1 (444 filas) | 0,0111 / 94,8 % |
| Answer check (33 items, EN/KO) | 27/33 (FP32: 27/33, sin perdidas) |
| Memoria NPU | 2,90 GiB (134 grafos, 1,9 s de carga) |
| Descarga | 5,4 GB, de los cuales 2,3 GB para el host (`pack/`) |

Nota del autor: el changelog del 24-12-2026 indica que los archivos fueron sustituidos; WikiText-2 KL bajó de 0,0337 a 0,0017 y la decodificación pasó de 81,78 a 87,01 ms por token, con un primer token más lento. Se recomienda descargar de nuevo en una carpeta vacía si la copia local es anterior.

No se publican benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete usa 2,90 GiB de DRAM en la NPU DX-M1 (grafos DXNN); el host ocupa 2,3 GB en disco.
- GPU recomendadas: no aplica; el modelo está compilado exclusivamente para NPU DX-M1 (DEEPX). No se ha validado en A100, H100 ni RTX 4090.
- Cabe en hardware de borde: la DX-M1 M.2, junto con CPU x86-64 con AVX2/FMA (Ryzen 5 9600X en los benchmarks).
- Opciones de despliegue: dx-open-runtime v0.7.2 sobre Ubuntu 26.04 x86-64 (con dxm1-open); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 87,0 ms por token decodificado; primer token en 10,1 s con prompt de 128 tokens; la lectura del prompt es token a token, lo que penaliza prompts largos.
- Requisitos adicionales: Python (uv), huggingface-hub, tokenizers < 1, cargador `hf download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct (base) | 3,09B | 32.768 | transformers / vLLM / llama.cpp | Qwen Research License | Hugging Face (Qwen) |
| Qwen2.5-3B-Instruct-DEEPX | 3,09B (8 bits DXNN) | 4.096 en pack (32.768 en base) | dx-open-runtime + NPU DX-M1 | Qwen Research License | Hugging Face (Xylolabs) |
| Otros modelos 3B para borde (Llama-3.2-3B, Gemma 2 2B) | 2-3B | 8.192 | llama.cpp / Ollama | Llama 3.2 / Gemma license | Hugging Face |

El autor no publica comparaciones formales de rendimiento frente a otras alternativas en NPU.

## Limitaciones y advertencias

- Licencia Qwen Research License: restricciones para uso comercial; revisar `LICENSE` y `NOTICE` antes de desplegar en producción.
- Dependencia exclusiva de hardware DEEPX DX-M1; no ejecuta en GPU ni CPU sin NPU.
- El prompt se lee token a token: los prompts largos tardan en empezar (10,1 s para 128 tokens); no apto para aplicaciones de baja latencia con prompts extensos.
- La tabla RoPE del pack cubre 4.096 posiciones, muy por debajo de las 32.768 del modelo base; no se recomienda superar 4.096 tokens.
- Riesgo de alucinación inherente a modelos de 3B; verificado en el answer check (27/33 aciertos en 33 ítems EN/KO).
- El reedición del 24-12-2026 indica que las copias antiguas pueden tener una divergencia KL con el modelo base de 0,0337, mucho peor que la actual (0,0017).
- `pack/` y `graphs/` solo funcionan juntos; descargar el repositorio completo a una carpeta vacía.
- El cálculo de las 8 entradas `down` más grandes en capas 1 a 7 depende del host, lo que puede introducir variabilidad entre configuraciones de CPU.
- No es un proyecto oficial de DEEPX; es una comunidad independiente (Xylolabs) y no está respaldado por DEEPX Co., Ltd.
- No hay documentación sobre soporte de tool calling o function calling en el runtime dx-open-runtime; las capacidades del modelo base no se traducen automáticamente en este paquete.
- Idioma y sesgos: el modelo base tiene sesgos conocidos de Qwen2.5 (predominantemente entrenado en inglés y chino); no se recomienda su uso en dominios sensibles sin evaluación adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq (herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Paper Qwen2.5 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Archivo de benchmarks del repo: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-DEEPX/blob/main/BENCHMARKS.md
- Archivo de licencia: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-DEEPX/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-DEEPX/blob/main/NOTICE
