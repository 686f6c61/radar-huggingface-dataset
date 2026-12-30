# zenlm/zen7-35b-a3b-mlx-4bit

## Resumen

Zen 7 Base 35B-A3B MLX 4-bit es una exportación cuantizada en 4 bits, empaquetada con la librería MLX, del modelo MoE Zen 7 Base 35B-A3B, desarrollado por Zen LM en colaboración con Hanzo AI y Zoo Labs Foundation. La etiqueta del modelo indica que se trata de un modelo de arquitectura Qwen4 MoE con 40 capas y 8 expertos enrutados por token de un total de 256, orientado a generación de texto conversacional y a flujos de trabajo de codificación agéntica (agentic-coding) con soporte declarado para MCP y "freehand".

La relevancia de este paquete reside en que permite ejecutar un modelo de mezcla de expertos de gran tamaño en hardware Apple Silicon con pesos ya cuantizados a 4 bits (y algunos módulos a 8 bits), sin necesidad de aplicar la cuantización por parte del usuario. El paquete ocupa 31.416.349.444 bytes repartidos en 8 archivos, lo que facilita su descarga y verificación mediante el archivo SHA256SUMS incluido.

El modelo declara soporte multilingüe con inglés y chino como idiomas principales, y una ventana de contexto configurada de 1.048.576 posiciones. Conviene advertir, como hace la propia model card, de que ese límite de posición no garantiza por sí solo la calidad de recuperación a lo largo de toda la longitud.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer de mezcla de expertos, 40 capas, 8 expertos enrutados de 256 por token, `ple_layer_ids = [2]`) |
| Parametros totales | No verificado en la ficha; la etiqueta del modelo indica "35B-A3B" (identificador, no una cifra verificada). El índice de tensores mapea 2.271 nombres en 7 shards (31.391.799.657 bytes) más 24.549.787 bytes de pesos de recurrencia |
| Parametros activos | 8 expertos enrutados por token (el dato "A3B" del identificador no está verificado) |
| Longitud de contexto | 1.048.576 posiciones (según `config.json`) |
| Tipos de cuantizacion | 4 bits en 586 módulos y 8 bits en 76 módulos; grupos de 64 (MLX) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX); pesos principales 4-bit/8-bit más archivo complementario de pesos de recurrencia |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo transformer con mezcla de expertos de inspiración Qwen4 MoE: 40 capas, 256 expertos totales con 8 enrutados por token, un `ple_layer_ids = [2]` (una capa de embedding posicional/parcheado en la capa 2) y un límite de 1.048.576 posiciones. El índice de tensores contiene 2.271 entradas repartidas en 7 shards de 31.391.799.657 bytes, a los que se añade un archivo aparte de pesos de recurrencia de 24.549.787 bytes (`extras/zen7_loop_weights.safetensors`). La cuantización MLX asigna 4 bits a 586 módulos y 8 bits a 76 módulos, con grupos de 64.

No se ha publicado información sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset, ni sobre si se emplearon técnicas de alineación como RLHF o DPO. La model card indica explícitamente que no acompaña a este paquete ningún informe de benchmarks y que la certificación de formato emparejado con el paquete BF16 permanece sin verificar; el manifiesto de este paquete corresponde a la release `v20261215-nullspace-v2f-r3`, mientras que el paquete BF16 identifica `v20261219-v2g-enso-v2-hardortho-a085`, sin que los registros disponibles establezcan que esta exportación derive de esa revisión BF16.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, modalidad conversacional).
- Codificación agéntica: el modelo se etiqueta con `agentic-coding` y `mcp`, lo que sugiere soporte para flujos de agentes y protocolo de contexto de modelo.
- Soporte multilingüe con inglés y chino como idiomas declarados.
- Capacidad de contexto extendido hasta 1.048.576 posiciones de configuración.
- Capacidad de "freehand" (etiqueta del modelo, sin detalle técnico disponible).
- Mecanismo de recurrencia mediante pesos adicionales (`zen7_loop_weights.safetensors`).
- Tool calling / function calling: no confirmado explícitamente en la información disponible; las etiquetas MCP y agentic-coding apuntan en esa dirección, pero no hay evidencia técnica detallada.

## Casos de uso

- Asistente de codificación integrado en IDE con soporte de agentes: el modelo puede orquestar ediciones multi-archivo en un bucle de varios pasos, aprovechando las etiquetas de agente y MCP y su ventana de contexto amplia.
- Atención al cliente automatizada en inglés y chino: la ventana de 1.048.576 posiciones permite gestionar sesiones de conversación largas y consultar documentación extensa, siempre que se valide la recuperación efectiva en longitudes altas.
- Análisis de repositorios completos: el modelo puede recibir grandes cantidades de código fuente en un único contexto, útil para revisiones de seguridad o auditorías de dependencias.
- Despliegue local en Apple Silicon para desarrolladores individuales: al estar empaquetado en MLX 4-bit con sus propios ficheros de verificación SHA256, puede ejecutarse en un Mac sin GPUs dedicadas ni servicios en la nube.
- Generación asistida en pipelines internos: su licencia Apache-2.0 permite integrarlo en productos comerciales, y la cuantización 4-bit reduce los requisitos de memoria frente al paquete BF16.
- Prototipado de agentes con MCP: la etiqueta `mcp` lo hace candidato para pruebas de interoperabilidad con servidores MCP, antes de validar la calidad real del tool calling en casos concretos.
- Documentación técnica y redacción bilingüe EN/ZH: suitable para equipos con contenido en ambos idiomas que necesiten resumir o traducir documentación larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card señala expresamente: "No benchmark report for this package accompanies the weights."

## Requisitos de hardware

- VRAM/ memoria unificada: el paquete ocupa 31.416.349.444 bytes en disco (4 bits en la mayoría de módulos, 8 bits en 76). La model card advierte de que el recuento de parámetros no está verificado, por lo que no debe inferirse tamaño de pesos ni VRAM a partir del identificador "35B-A3B".
- Plataforma: Apple Silicon exclusivamente, porque la librería es MLX (no admiten GGUF, vLLM ni TGI nativos para estos pesos).
- GPUs recomendadas: equipos Apple con memoria unificada alta (Mac Studio o MacBook Pro con 64 GB o más, orientativo y no confirmado oficialmente); no se especifican modelos de GPU NVIDIA.
- Cabe en consumer GPU: no aplica; está pensado para hardware Apple. No hay datos publicados sobre su comportamiento en GPUs NVIDIA.
- Opciones de despliegue: MLX (librería nativa), descarga con `hf download` y verificación con SHA256SUMS. No se documentan integraciones con Ollama, llama.cpp, vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros (identificador) | Contexto | Formato / librería | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zen7-35b-a3b-mlx-4bit | 35B-A3B (no verificado) | 1.048.576 posiciones | Safetensors MLX 4-bit/8-bit | Apache-2.0 | Hugging Face (514 descargas, 10 likes) |
| zenlm/zen7-35b-a3b (BF16) | 35B-A3B | 1.048.576 (misma config) | Safetensors BF16 | Apache-2.0 (según la model card) | Hugging Face |
| Otros MoE comparables (Qwen3 MoE, Mixtral, etc.) | no disponible en esta ficha | no disponible | GGUF, safetensors, etc. | variable | amplia |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable frente a otros MoE del mismo rango de parámetros.

## Limitaciones y advertencias

- No hay informe de benchmarks que acredite rendimiento en MMLU, HumanEval, GSM8K u otras tareas.
- El recuento de parámetros sin verificar impide calcular con precisión el presupuesto de memoria.
- La ventana de contexto de 1.048.576 posiciones es solo un límite configurado; la calidad de recuperación real a esa longitud no se ha acreditado.
- La revisión del paquete MLX 4-bit (`v20261215-nullspace-v2f-r3`) no está certificada como derivada del paquete BF16 (`v20261219-v2g-enso-v2-hardortho-a085`), por lo que pueden existir diferencias numéricas entre ambos.
- La cuantización 4-bit en módulos sensibles puede degradar la precisión; los módulos cuantizados a 8 bits (76) parecen compensar parcialmente este punto, pero no se detalla cuáles.
- Licencia Apache-2.0: permite uso comercial, aunque conviene revisar el archivo NOTICE para atribuciones adicionales.
- Riesgo de alucinación no evaluado; no se han publicado estudios de sesgo, toxicidad ni seguridad.
- Soporte multilingüe declarado limitado a inglés y chino ("multilingual" como etiqueta genérica, sin lista explícita); otros idiomas, incluido el español, no están garantizados.
- El soporte de tool calling, MCP y "freehand" depende de etiquetas del modelo sin documentación técnica detallada que demuestre su eficacia.
- Es un paquete específico para Apple MLX: no es portable a entornos con GPU NVIDIA sin reconvertir a otro formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Modelo base BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/NOTICE
- Sumas de verificación SHA256: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Índice de tensores: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/model.safetensors.index.json
- Configuración: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/config.json
- Manifiesto MLX: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/zen7_mlx_manifest.json
- Pesos de recurrencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/extras/zen7_loop_weights.safetensors
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
