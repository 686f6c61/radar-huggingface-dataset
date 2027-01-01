# zeekay/zen7-35b-a3b-mlx-6bit

## Resumen

Zen 7 Base 35B-A3B MLX 6-bit es un paquete cuantizado a 6 bits en formato MLX de Zen 7 Base 35B-A3B, un modelo de lenguaje de arquitectura híbrida de mezcla de expertos (MoE) orientado a codificación agéntica y despliegue en Apple Silicon. Esta ficha corresponde a la edición de investigación de Zach Kelling (`zeekay`), un fork personal derivado del repositorio canónico `zenlm/zen7-35b-a3b-mlx-6bit` publicado por Zen LM, Hanzo AI y Zoo Labs Foundation.

El modelo resuelve el problema de ejecutar un transformer MoE de gran tamaño con 40 capas y 256 expertos enrutados (8 activos por token) dentro de la memoria unificada de un Mac con chip de la serie M, empleando cuantización 6-bit sobre 586 módulos y 8-bit sobre 76, con grupos de 64. Su relevancia radica en que ofrece un contexto declarado de 1.048.576 posiciones junto con soporte de etiquetas orientadas a agentes (MCP, codificación agéntica), aunque el propio autor advierte de que el límite de posiciones no garantiza calidad de recuperación en toda esa longitud.

El paquete ocupa 45.225.165.847 bytes repartidos en 10 archivos (9 shards de pesos más pesos de recurrencia), con licencia Apache-2.0 y soporte declarado de inglés, chino y multilingüe. No acompaña a los pesos ningún informe de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (configuración `qwen4_moe` en MLX) |
| Parametros totales | No disponible (el recuento de 35B-A3B del nombre no está verificado; el autor advierte de que el recuento de parámetros no debe usarse para inferir tamaño de pesos) |
| Parametros activos | No disponible (la configuración indica 8 expertos enrutados por token de 256, pero no se publica el número de parámetros activos) |
| Longitud de contexto | 1.048.576 posiciones declaradas en la configuración |
| Tipos de cuantizacion | 6-bit (586 módulos) y 8-bit (76 módulos), con grupos de 64 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (9 shards, 45.200.616.060 bytes) más `extras/zen7_loop_weights.safetensors` (24.549.787 bytes); librería MLX |

## Arquitectura y entrenamiento

La configuración de Zen 7 Hybrid MoE especifica 40 capas, 256 expertos con 8 enrutados por token, `ple_layer_ids = [2]` y un límite de 1.048.576 posiciones. La nomenclatura "Hybrid MoE" y los pesos de recurrencia incluidos aparte (`zen7_loop_weights.safetensors`) apuntan a un esquema híbrido que combina capas MoE con mecanismos recurrentes, aunque la model card no detalla el diseño interno ni la proporción de capas de cada tipo. La indexación de tensores abarca 2.271 nombres en 9 shards.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se especifica la innovación técnica concreta más allá de la propia arquitectura híbrida. El paquete MLX declara la release `v20261215-nullspace-v2f-r3`, mientras que el paquete BF16 del repositorio canónico declara `v20261219-v2g-enso-v2-hardortho-a085`; el autor señala explícitamente que los registros disponibles no establecen que esta exportación MLX derive de esa revisión BF16.

Esta edición es un fine-tune (`base_model_relation: finetune`) sobre `zenlm/zen7-35b-a3b-mlx-6bit`, es decir, un fork de investigación sobre el paquete MLX canónico, no un reentrenamiento desde cero.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, `conversational`).
- Codificación agéntica: las etiquetas del modelo incluyen `agentic-coding` y `mcp` (Model Context Protocol), lo que indica orientación a flujos de agentes con herramientas.
- Soporte declarado de integración con herramientas mediante MCP; no se documenta explícitamente function calling nativo en el README.
- Multilingüismo declarado con inglés, chino y categoría multilingüe.
- Arquitectura MoE con 256 expertos y 8 activos por token, lo que reduce el coste de inferencia respecto a un modelo denso de parámetros equivalentes.
- Contexto muy largo (1.048.576 posiciones declaradas), condicionado a la advertencia del autor sobre la calidad de recuperación.
- Empaquetado nativo para Apple Silicon mediante MLX, con cuantización mixta 6/8 bits.
- Capacidades de razonamiento matemático, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación en local en un Mac con chip de la serie M: el paquete MLX 6-bit está pensado para ejecutarse en memoria unificada de Apple Silicon sin GPU dedicada, lo que permite usar el modelo como copiloto de código integrado en el flujo de trabajo del desarrollador sin enviar código a servicios en la nube.
- Agente de automatización con MCP: las etiquetas `mcp` y `agentic-coding` indican que el modelo está orientado a coordinar llamadas a herramientas a través del Model Context Protocol, útil para construir agentes que consulten ficheros, ejecuten comandos o accedan a APIs locales en tareas multi-paso.
- Análisis de repositorios extensos: el contexto declarado de 1.048.576 posiciones permite cargar bases de código completas o documentación extensa en una sola pasada, siempre que la calidad de recuperación se valide empíricamente para la tarea concreta.
- Investigación y experimentación con arquitecturas MoE híbridas: la edición de investigación de Zach Kelling incluye pesos de recurrencia separados y metadatos de release, lo que la hace adecuada para estudiar el comportamiento de capas recurrentes y el enrutado de expertos en un entorno MLX reproducible.
- Pipelines de generación de texto multilingüe inglés-chino: el soporte declarado de ambos idiomas cubre casos de traducción y atención al cliente bilingüe, aunque no se publican evaluaciones específicas de calidad lingüística.
- Prototipado rápido sin infraestructura cloud: al ser un paquete MLX autónomo de 45,2 GB con sumas SHA-256 incluidas, permite reproducir experimentos en un portátil o estación Mac, verificando la integridad del snapshot con `--revision`.
- Cumplimiento y trazabilidad de artefactos: el repositorio incluye `SHA256SUMS` con digest individual por archivo, lo que facilita la verificación de integridad en entornos de investigación con requisitos de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No benchmark report for this package accompanies the weights".

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible. El autor advierte de que no debe inferirse el tamaño de pesos ni la VRAM a partir del recuento de parámetros. Como referencia del artefacto, los pesos suman 45.225.165.847 bytes (unos 42,1 GiB) en 9 shards más los pesos de recurrencia, por lo que la huella en memoria será al menos del orden del tamaño del repositorio.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon; no se documenta soporte para CUDA (A100, H100) ni para RTX 4090 en esta información.
- Cabe en GPU de consumo: no disponible para GPU NVIDIA. En Apple Silicon, el tamaño del repositorio (~42 GiB) exige equipos con memoria unificada alta (por ejemplo, configuraciones de 64 GB o superiores); la model card no confirma configuraciones mínimas.
- Opciones de despliegue: MLX (librería declarada). El paquete no indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato safetensors de MLX no es directamente cargable por esos motores sin conversión.
- Latencia y throughput estimados: no disponible.
- Verificación de integridad: se recomienda descargar con `hf download` en un directorio limpio y validar con `shasum -a 256 -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen7-35b-a3b-mlx-6bit | no disponible (nombre 35B-A3B sin verificar; 8/256 expertos activos) | 1.048.576 posiciones declaradas | Sin benchmarks publicados | Apache-2.0 | MLX, Apple Silicon |
| zenlm/zen7-35b-a3b-mlx-6bit (canónico) | no disponible | 1.048.576 posiciones declaradas (según configuración compartida) | Sin benchmarks publicados en la información disponible | Apache-2.0 | MLX, Apple Silicon |
| zenlm/zen7-35b-a3b (BF16) | no disponible | no disponible en esta ficha | no disponible | no disponible en esta ficha | Safetensors BF16 |
| Alternativas comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con los repositorios de la propia familia Zen LM. No se dispone de datos de benchmarks ni de especificaciones de modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del nombre (35B-A3B) está sin verificar y no debe usarse para estimar pesos ni VRAM; el autor lo advierte explícitamente.
- No acompaña a los pesos ningún informe de benchmarks, por lo que el rendimiento real en tareas concretas es desconocido.
- La longitud de contexto declarada de 1.048.576 posiciones no establece calidad de recuperación sobre esa longitud; es una advertencia literal del autor.
- Los registros disponibles no establecen que esta exportación MLX derive de la revisión BF16 `v20261219-v2g-enso-v2-hardortho-a085`; puede haber divergencias con el modelo canónico.
- La certificación de formato emparejado (paired-format certification) permanece sin verificar según el README.
- Es un fork personal de investigación (`zeekay-edition`), con 0 descargas y 0 likes en el momento de la consulta; el soporte y mantenimiento comunitario son nulos.
- Riesgo de alucinación: no cuantificado por el autor; al ser un modelo base (`Zen 7 Base`) con fine-tune, conviene aplicar controles de verificación en producción.
- Sesgos conocidos: no documentados; el entrenamiento no se detalla, por lo que las sesgos por composición de datos son desconocidos.
- Restricciones de licencia: Apache-2.0 acorde con el repositorio canónico; permite uso comercial con atribuciones, aunque las atribuciones y el NOTICE del repositorio canónico deben conservarse.
- Soporte de idiomas declarado como inglés, chino y multilingüe, sin evaluación publicada por idioma.
- Compatibilidad: al ser MLX, no es directamente usable en infraestructura NVIDIA sin conversión de formato, lo que limita el despliegue en producción en servidores tradicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zeekay/zen7-35b-a3b-mlx-6bit
- Repositorio canónico MLX 6-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Paquete BF16 canónico: https://huggingface.co/zenlm/zen7-35b-a3b
- Sumas de verificación: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/NOTICE
- Sitio Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Paper o repositorio de código adicional: no disponible en la información proporcionada.
