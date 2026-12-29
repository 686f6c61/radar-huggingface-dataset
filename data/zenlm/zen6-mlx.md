# zenlm/zen6-mlx

## Resumen

Zen 6 27B · MLX es la edición para Apple Silicon de Zen 6 27B, un modelo denso de generación de texto derivado mediante ajuste fino de Qwen/Qwen3.8-27B. Lo publica zenlm (con créditos a Hanzo AI, Inc. y Zoo Labs Foundation) y se distribuye en formato MLX cuantizado, con configuración mixta de 4 y 8 bits pensada para ejecutarse en hardware de Apple.

El paquete expone una configuración de 64 capas, tamaño oculto de 5.120 y 262.144 posiciones de contexto, con 1.847 tensores repartidos en 4 shards (18.939.374.677 bytes). La cuantización por defecto es de 4 bits con grupos de 64; 384 de los 498 módulos cuantizados usan ese ajuste y los 114 restantes, en las capas 40 a 63, se asignan a 8 bits. La licencia es Apache-2.0.

Su relevancia ahora es doble: por un lado, ofrece una ventana de contexto de 262.144 tokens en un modelo de 27B ejecutable localmente en Apple Silicon; por otro, incluye un informe de evaluación propio (SEI v1.0) con 56,22/100 sobre 179 ítems en 25 familias, lo que permite juzgar el rendimiento con datos verificables en lugar de afirmaciones genéricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen/Qwen3.8-27B (64 capas, hidden size 5.120) |
| Parametros totales | No disponible de forma verificada (el recuento de parámetros del repo no está verificado; el repo ocupa 27,6 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 posiciones |
| Tipos de cuantizacion | MLX: 4 bits por defecto (grupos de 64) y 8 bits en capas 40–63 (grupos de 64); 384 módulos en 4 bits y 114 en 8 bits |
| Idiomas soportados | Inglés, chino y multilingüe (según tags de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, 1.847 tensores |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 64 capas con tamaño oculto de 5.120, derivado por ajuste fino de Qwen/Qwen3.8-27B y empaquetado con la librería MLX para Apple Silicon. La configuración declara 262.144 posiciones de contexto. El índice de tensores mapea 1.847 nombres a 4 shards que suman 18.939.374.677 bytes, y de los 498 módulos cuantizados, 384 emplean el ajuste por defecto de 4 bits y 114 (capas 40–63) usan 8 bits, ambos con grupos de 64.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card tampoco describe innovaciones técnicas adicionales más allá de la cuantización mixta por capas y el empaquetado MLX. El informe de evaluación se ejecutó con herramientas, HMEM y test-time training desactivados y sin banco PLE montado, puntuando la primera respuesta sin ayuda.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas (etiqueta multilingüe).
- Razonamiento y resolución de problemas de ingeniería, matemáticas, ciencias físicas, ciencias numéricas y sistemas software, según las familias del informe SEI v1.0.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Ejecución local en Apple Silicon mediante MLX, con cuantización mixta 4/8 bits.
- Capacidades de tool calling, agentes o modo de razonamiento explícito: no disponibles en la información proporcionada (en la evaluación se indica que las herramientas estaban desactivadas).

## Casos de uso

- Asistente local en Mac para desarrolladores: el modelo se ejecuta con MLX en Apple Silicon y su contexto de 262.144 tokens permite cargar repositorios o documentación extensa en una sola sesión.
- Análisis de documentos largos: informes técnicos, contratos o expedientes de cientos de miles de tokens pueden procesarse en una única pasada sin troceado agresivo.
- Soporte técnico multilingüe: al cubrir inglés, chino y otros idiomas, sirve para atención al cliente y documentación técnica en entornos mixtos.
- Evaluación de sistemas software: el informe SEI muestra buen desempeño relativo en Software Systems (15,00/20) y Engineering Design (16,67/20), lo que lo hace apto para asistencia en diseño y revisión de código.
- Prototipado sin GPU dedicada: al no requerir CUDA, es útil en equipos de desarrollo con Mac para pruebas de pipelines de generación de texto antes de desplegar en servidor.
- Generación asistida con verificación de integridad: el repo incluye SHA256SUMS, lo que permite integrar el modelo en flujos de despliegue con verificación de artefactos.

## Benchmarks y rendimiento

El informe SEI v1.0 (evaluación MLX del 2026-12-25) registra una puntuación global de 56,22/100 sobre 179 ítems en 25 familias, con herramientas, HMEM y test-time training desactivados y sin banco PLE montado. Cada dominio vale 20 puntos:

| Dominio | Items | Puntos |
|---|---:|---:|
| Engineering Design | 40 | 16,67 / 20 |
| Mathematics | 35 | 5,78 / 20 |
| Numerical Science | 46 | 13,33 / 20 |
| Physical Science | 34 | 5,44 / 20 |
| Software Systems | 24 | 15,00 / 20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card advierte de que ningún fichero individual del paquete tiene el digest de artefacto registrado en el informe y que la puntuación se aplica a la ejecución MLX registrada. La certificación de formato emparejado figura como no verificada.

## Requisitos de hardware

- El repositorio pesa 27,6 GB, lo que da una referencia del espacio en disco necesario para los pesos cuantizados en MLX.
- Diseñado para Apple Silicon; el formato MLX no está pensado para GPU NVIDIA (para ese caso, la model card remite a Zen 6 NVFP4).
- VRAM unificada estimada: no disponible de forma verificada; con 27,6 GB de pesos, el equipo debe disponer de memoria unificada suficiente para los pesos más la caché KV de 262.144 posiciones.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; no se especifican modelos concretos.
- Opciones de despliegue: librería MLX; el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no están indicados para este paquete.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zenlm/zen6-mlx | No verificado (modelo 27B denso) | 262.144 | Apache-2.0 | MLX safetensors 4/8 bits | Edición para Apple Silicon |
| Qwen/Qwen3.8-27B (modelo base) | 27B (según nomenclatura) | No disponible | No disponible | No disponible | Base del ajuste fino |
| mlx-community/Qwen3.8-27B-4bit | No disponible | No disponible | No disponible | MLX 4 bits | Crédito citado por el autor |
| zenlm/zen6 (NVFP4) | No disponible | No disponible | No disponible | NVFP4 | Edición para NVIDIA |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; la puntuación global de 56,22/100 y las notas bajas en Mathematics (5,78/20) y Physical Science (5,44/20) indican debilidad en tareas cuantitativas.
- Limitaciones de idioma: la card declara inglés, chino y multilingüe sin detallar coberturas concretas.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las atribuciones incluidas en NOTICE.
- El recuento de parámetros del repo no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de ese valor.
- La certificación de formato emparejado figura como no verificada y ningún fichero coincide con el digest de artefacto del informe de evaluación.
- La evaluación se realizó con herramientas, HMEM, test-time training y banco PLE desactivados; los resultados en configuraciones con esas funciones pueden diferir.
- El paquete está orientado a Apple Silicon; no es directamente desplegable en GPU NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Crédito MLX 4-bit: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Edición NVFP4: https://huggingface.co/zenlm/zen6
- Checksums: https://huggingface.co/zenlm/zen6-mlx/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-mlx/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-mlx/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- CEO: https://www.linkedin.com/in/antje-worring/
- CTO: https://www.linkedin.com/in/zeekay/
