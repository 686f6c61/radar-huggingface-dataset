# Xylolabs/KORMo-Web-11B-MLX-8bit

## Resumen
KORMo-Web-11B-MLX-8bit es una cuantización de 8 bits en formato MLX de KORMo-VL/KORMo-Web-11B, un modelo de lenguaje de 10,76 mil millones de parámetros con decodificador de estilo Llama. Lo publica Xylolabs y está pensado para ejecutarse con `mlx-lm` en hardware Apple Silicon, lo que permite desplegar un modelo de ~11B en memoria unificada de Mac con una huella de pesos de 11,43 GB.

Aunque el modelo original es multimodal (pipeline `image-text-to-text`), esta variante contiene únicamente los pesos de lenguaje, es decir, no incluye el proyector visual ni procesa imágenes. El interés actual reside en que ofrece una cuantización de 8 bits con pérdida mínima frente a BF16: la divergencia KL en WikiText-2 es de 0,000651 y la coincidencia top-1 del 98,74 %, muy superior a la variante de 4 bits del mismo autor.

La licencia Apache 2.0 y el soporte nativo de coreano e inglés lo hacen adecuado para aplicaciones bilingües ko-en en entornos locales, sin depender de GPU NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con decodificador de estilo Llama (según el autor) |
| Parámetros totales | 10,76 mil millones |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (MLX); existe también una variante de 4 bits del mismo autor |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (11,4 GB de repositorio) |

## Arquitectura y entrenamiento
El modelo base es un decodificador Llama de 10,76B parámetros según la descripción del autor. Esta publicación es una cuantización post-entrenamiento a 8 bits realizada con el ecosistema MLX de Apple. No se detalla en la información disponible la composición del dataset de entrenamiento del modelo original, ni si se aplicaron técnicas de RLHF, DPO o instrucción supervisada, ni el número de tokens empleados.

La innovación principal de esta ficha es la cuantización: el autor reporta métricas de fidelidad frente al modelo BF16 en tres dominios (WikiText-2, conversacional y texto largo), con divergencias KL del orden de 10⁻⁴ y coincidencia top-1 superior al 98,7 % en los tres casos. Ese nivel de fidelidad es notable para 8 bits y justifica el mayor tamaño de pesos (11,43 GB) frente a la variante de 4 bits (6,56 GB), cuyo KL sube dos órdenes de magnitud (0,048 en WikiText-2).

## Capacidades
- Generación de texto en coreano e inglés, orientada a tareas de tipo web y conversacional.
- Conversación multiturno (etiqueta `conversational`).
- Cuantización optimizada para inferencia en Apple Silicon mediante `mlx-lm`.
- El modelo base es multimodal (`image-text-to-text`), pero esta variante contiene solo pesos de lenguaje: no procesa imágenes.
- Uso directo con `mlx-lm` 0.32.2 tanto en modo generación (`mlx_lm.generate`) como en modo chat (`mlx_lm.chat`).
- No se documentan capacidades específicas de tool calling, razonamiento agente ni modo thinking en la información disponible.

## Casos de uso
- Asistentes conversacionales bilingües ko-en en local: desplegado con `mlx_lm.chat`, el modelo mantiene diálogos multiturno sin salida a la nube, útil en entornos con requisitos de privacidad sobre hardware Mac.
- Generación de texto en coreano para contenidos web: el nombre y la orientación del modelo base y la etiqueta de idioma coreano indican que el entrenamiento está adaptado a textos de web, adecuado para resúmenes o reescritura en ese idioma.
- Prototipado de aplicaciones en Apple Silicon: gracias a la integración con MLX y `mlx-lm`, se puede integrar en scripts de Python sin configuración de GPU CUDA.
- Evaluación de cuantizaciones: el repositorio publica métricas de fidelidad y scripts de comparación, por lo que sirve como referencia práctica para estudiar el impacto de la cuantización 8-bit frente a 4-bit en un modelo de ~11B.
- Despliegue local de un chatbot de dominio general en Macs con memoria unificada de 16 GB o más, usando la versión 4-bit cuando la memoria sea limitada.
- Investigación sobre modelos Llama en MLX: al ser un decodificador Llama estándar en formato MLX, permite experimentos de fine-tuning o evaluación con herramientas existentes del ecosistema `mlx-lm`.

## Benchmarks y rendimiento

Fidelidad frente a BF16 publicada por el autor:

| Variante | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Texto largo KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 11,43 GB | 0,000651 | 98,740 % | 0,001227 | 98,804 % | 0,000587 | 98,900 % |
| Xylolabs MLX 4-bit | 6,564 GB | 0,048169 | 90,309 % | 0,101587 | 90,059 % | 0,037632 | 91,113 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio menciona un archivo `BENCHMARKS.md` con más datos, pero su contenido no se incluye en el material disponible.

## Requisitos de hardware
- Memoria necesaria: los pesos 8-bit suman 11,43 GB; en la práctica se recomienda un equipo con al menos 16 GB de memoria unificada para cargar el modelo y generar sin presión excesiva de memoria.
- Hardware objetivo: Apple Silicon (serie M), ya que la librería requiere MLX; no es compatible con GPU NVIDIA mediante CUDA sin reconversión de formato.
- Configuración de consumo: con 16 GB de memoria unificada debería caber justo, y 24 o 32 GB son cómodos para contextos largos y uso en chat.
- Alternativa para equipos con menos memoria: la variante de 4 bits del mismo autor ocupa 6,56 GB.
- Opciones de despliegue: `mlx-lm` 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`; también se referencia una guía en modelzoo.xylolabs.com.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KORMo-Web-11B-MLX-8bit (este modelo) | 10,76B | No disponible | KL 0,000651 en WikiText-2 frente a BF16; top-1 98,74 % | Apache 2.0 | Hugging Face, 480 descargas |
| Xylolabs KORMo-Web-11B-MLX-4bit | 10,76B (mismo base) | No disponible | KL 0,048169 en WikiText-2; top-1 90,31 % | Apache 2.0 | Hugging Face, mismo autor |
| KORMo-VL/KORMo-Web-11B (base) | 10,76B | No disponible | Versión BF16 de referencia, multimodal | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de tamaño comparable en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias
- Solo admite coreano e inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Es una variante de solo texto: no realiza comprensión de imágenes pese a que el modelo base es `image-text-to-text`.
- La longitud de contexto no está documentada, por lo que debe validarse experimentalmente antes de usarlo en producción con entradas largas.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de veracidad ni de instrucción segura en el material disponible.
- Sesgos desconocidos: no se describe la composición del dataset ni filtros de seguridad.
- Restricción de plataforma: requiere MLX (Apple Silicon); no funciona directamente en CUDA.
- Licencia Apache 2.0 permite uso comercial, pero obliga a incluir la licencia y las atribuciones en redistribuciones.
- Fiabilidad de la metadata: el recuento de parámetros es el declarado por el autor y no está verificado; el modelo tiene pocas descargas, lo que reduce la evidencia de uso en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Variante 4-bit: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-4bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/kormo-web-11b-mlx-8bit/
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Métricas adicionales: archivo `BENCHMARKS.md` dentro del repositorio
