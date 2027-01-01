# zooai/zen7-35b-a3b-mlx-3bit

## Resumen
Zen 7 Base 35B-A3B MLX 3-bit es un paquete de inferencia en formato MLX, cuantizado a 3 bits, publicado por zooai como edicion distribucion de investigacion de Zoo Labs Foundation (organizacion 501(c)(3)). Deriva del modelo canonico zen7-35b-a3b-mlx-3bit del usuario zenlm, y a su vez del BF16 zen7-35b-a3b (Bronze package identificado como v20261219-v2g-enso-v2-hardortho-a085). El objetivo declarado es la investigacion abierta en DeAI y DeSci y la evolucion federada en zoo.network.

La arquitectura es un transformer híbrido MoE con 40 capas, 256 expertos enrutados, 8 expertos activos por token y una ventana de contexto declarada de 1.048.576 posiciones. El etaquedado MLX asigna 3 bits a 586 modulos y 8 bits a 76, con grupos de 64. Los pesos ocupan 24,49 GB en 5 shards safetensors, mas un fichero extra de pesos recurrentes ("recurrence weights") de 24,5 MB.

Es relevante para desarrolladores que trabajan en Apple Silicon y quieren ejecutar localmente un modelo MoE de gran contexto sin depender de GPUs NVIDIA. No obstante, el propio README advierte de que no acompanan benchmarks y de que la certificacion en formato emparejado (paired-format) no esta verificada, lo que condiciona cualquier evaluacion de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (tipo qwen4_moe) |
| Parametros totales | 35B-A3B (etiqueta de nombre; recuento no verificado) |
| Parametros activos | 3B (etiqueta de nombre; recuento no verificado) |
| Longitud de contexto | 1.048.576 posiciones (configuracion declarada) |
| Tipos de cuantizacion | MLX 3 bits (586 modulos) y 8 bits (76 modulos), grupos de 64 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); 5 shards; 24.487.391.175 bytes |

## Arquitectura y entrenamiento
La configuracion Zen 7 Hybrid MoE especifica 40 capas, 8 expertos enrutados por token de un total de 256, `ple_layer_ids = [2]` y un limite de posiciones de 1.048.576. Incluye un fichero companion de pesos recurrentes (`extras/zen7_loop_weights.safetensors`, 24.549.787 bytes), lo que sugiere un componente recurrente o de bucle adicional al bloque MoE estandar. El tensor index mapea 2.271 nombres de tensor a 5 shards.

El modelo parte de un finetune del paquete MLX canonico zenlm/zen7-35b-a3b-mlx-3bit, y este a su vez de un BF16 (zenlm/zen7-35b-a3b) con release v20261219-v2g-enso-v2-hardortho-a085; sin embargo, el autor advierte que los registros disponibles no permiten establecer que esta exportacion MLX provenga de esa revision BF16. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades
- Generacion de texto y conversacion multilingue (en, zh y multilingue).
- Especializacion declarada en "agentic coding", segun las etiquetas del repositorio.
- Soporte de MCP (Model Context Protocol), indicado en etiquetas, lo que orienta a integracion con herramientas y flujos agenticos.
- Etiqueta "freehand" y "zoo-edition", sin definicion tecnica en la informacion disponible.
- Ventana de contexto declarada muy amplia (1.048.576 posiciones), aunque el propio autor matiza que el limite de posicion no implicita calidad de recuperacion en toda esa longitud.
- No se confirma soporte de vision, audio, thinking mode ni function calling explicito en la informacion disponible.

## Casos de uso
- Asistente de codigo agentico en macOS: el modelo soporta etiquetas de agente y MCP, y el formato MLX permite ejecutarlo en Apple Silicon via MLX, adecuado para editores y agentes locales de refactorizacion.
- Investigacion local en DeAI/DeSci: la distribucion declara fines de investigacion colectiva y evolucion federada en zoo.network, y el acceso Apache-2.0 facilita la redistribucion en entornos academicos.
- Analisis de documentos extensos: la ventana declarada de 1.048.576 posiciones permitiria procesar repositorios completos o corpus largos, con la cautela sobre la calidad real de recuperacion a esa distancia.
- Exploracion de arquitecturas MoE hibridas: los pesos recurrentes extra y la cuantizacion mixta (3/8 bits) lo convierten en un banco de pruebas para studying eficiencia MoE en hardware Apple.
- Prototipos de orquestacion multi-agente sobre MCP: la etiqueta MCP sugiere idoneidad para connectores de herramientas en pipelines experimentales.
- Linea base de comparacion para cuantizaciones alternativas: al existir paquete BF16 y MLX 3-bit, se puede comparar degradacion por cuantizacion, aunque sin benchmarks oficiales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no acompana ningun informe de benchmarks con estos pesos.

## Requisitos de hardware
- El paquete MLX esta disenado para Apple Silicon (chips M-series), no para CUDA; no se recomienda asumir despliegue en A100/H100 sin reconversion previa.
- Tamaño del repo: 24,5 GB en 6 ficheros (24.511.940.962 bytes), lo que condiciona la RAM unificada necesaria: en la practica, al menos 32 GB de memoria unificada para cargar el pack completo en Apple Silicon.
- No cabe en GPUs consumer tipo RTX 4090 (24 GB VRAM) sin cuantizacion adicional o reconversion, y no es un formato compatible con CUDA de forma directa.
- Opciones de despliegue: libreria MLX (mlx, mlx-lm) en macOS; vLLM, llama.cpp, Ollama y TGI no son compatibles con el formato MLX 3-bit sin conversion a GGUF/safetensors estandar.
- Latencia y throughput: no disponibles.
- Verificacion de integridad recomendada: descarga con `hf download` y comprobacion con `shasum -a 256 -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zen7-35b-a3b-mlx-3bit (zooai) | 35B-A3B (no verificado) | 1.048.576 | MLX safetensors 3/8 bits | Apache-2.0 | Paquete MLX 3-bit; sin benchmarks |
| zenlm/zen7-35b-a3b (BF16) | 35B-A3B | no disponible en la info | safetensors BF16 | Apache-2.0 (segun origen) | Release v20261219-v2g; relacion con este pack no establecida |
| zenlm/zen7-35b-a3b-mlx-3bit | no disponible | no disponible | MLX safetensors | Apache-2.0 (segun origen) | Maestro canonico del que deriva este |

Alternativas fuera del ecosistema Zen: no disponible en la informacion proporcionada.

## Limitaciones y advertencias
- No hay benchmarks oficiales; el rendimiento real en tareas agenticas y de codigo no esta verificado.
- La certificacion en formato emparejado (paired-format) no esta verificada por el autor.
- No consta que este export MLX provenga de la revision BF16 v20261219-v2g, lo que puede introducir divergencias respecto al modelo de referencia.
- La ventana de 1.048.576 posiciones es un limite de configuracion; el autor advierte que no garantiza calidad de recuperacion a esa longitud.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; corresponderra evaluarlos con pruebas propias.
- Idiomas: solo en y zh declarados; el soporte multilingue adicional no se detalla.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se publicita como distribucion de investigacion y conviene revisar el NOTICE de atribuciones.
- Reputacion del repo: 0 descargas y 0 likes en el momento de la consulta; es una publicacion muy reciente (2027-01-01).
- Hardware: limitado a Apple Silicon; no hay ruta CUDA documentada.

## Enlaces
- Hugging Face: https://huggingface.co/zooai/zen7-35b-a3b-mlx-3bit
- Modelo canonico: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Paquete BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Checksums: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/NOTICE
- web: https://zenlm.io
- web: https://hanzo.ai
- web: https://zoo.ngo
- web: https://zoo.network
- web: https://www.linkedin.com/in/antje-worring/
- web: https://www.linkedin.com/in/zeekay/
