# zeekay/zen7-cyber-35b-a3b-mlx-4bit

## Resumen

Zen 7 Cyber 35B-A3B MLX 4-bit es un fork de investigacion personal (edicion de Zach Kelling, zeekay) del paquete canonico `zenlm/zen7-cyber-35b-a3b-mlx-4bit`, el especialista en ciberseguridad defensiva de la familia Zen 7 de Zen LM. Se distribuye como checkpoint cuantizado a 4 bits en formato MLX, pensado para ejecutarse en Apple Silicon mediante el framework MLX, e incluye algunos modulos a 8 bits.

El modelo sigue una arquitectura MoE hibrida con 40 capas, 8 expertos enrutados por token de un total de 256, y una ventana de posiciones declarada de 1.048.576. La model card advierte explicitamente de que el limite de posiciones no garantiza calidad de recuperacion sobre esa longitud. El paquete registra 57 tensores fusionados y un total de 2.271 nombres de tensor distribuidos en 7 shards de 31.391.799.481 bytes, mas 24.549.824 bytes de pesos de recurrencia en un archivo extra.

Su relevancia ahora es limitada y debe interpretarse con cautela: el repositorio tiene 0 descargas y 0 likes, no acompana ningun informe de benchmarks, y la propia model card senala que el manifiesto de release no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, lo que impide vincular los archivos publicados con el sello de version `v20261222-v2g-hardortho-a085`. La certificacion de formato emparejado figura como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (tipo `qwen4_moe`), 40 capas, 8 expertos enrutados por token de 256, `ple_layer_ids = [2]` y pesos de recurrencia adicionales |
| Parametros totales | No disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos) |
| Parametros activos | No disponible (8 de 256 expertos enrutados por token) |
| Longitud de contexto | 1.048.576 posiciones segun `config.json` (la propia card advierte de que el limite de posiciones no establece calidad de recuperacion sobre esa longitud) |
| Tipos de cuantizacion | 4 bits en 586 modulos indexados y 8 bits en 76 modulos, todos con grupos de 64 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 7 shards de 31.391.799.481 bytes; archivo extra `extras/zen7_loop_weights.safetensors` de 24.549.824 bytes; total del repo 31.416.349.305 bytes en 8 archivos |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 40 capas que enruta cada token a 8 expertos de un total de 256, con una capa de embeddings posicionales concreta (`ple_layer_ids = [2]`) y un conjunto adicional de pesos de recurrencia empaquetados aparte en `extras/zen7_loop_weights.safetensors` (24.549.824 bytes), lo que sugiere un mecanismo recurrente o de bucle sobre la pila principal. El paquete especializado registra 57 tensores fusionados y la configuracion MLX asigna 4 bits a 586 modulos y 8 bits a 76, todos con grupos de 64.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento: la model card no los documenta. El paquete es un fork de investigacion derivado del maestro canonico `zenlm/zen7-cyber-35b-a3b-mlx-4bit`, cuya base a su vez es `zenlm/zen7-35b-a3b`, y no acompanan resultados de benchmarks. El manifiesto de release (`v20261222-v2g-hardortho-a085`) discrepa de los checksums actuales de `config.json` y `tokenizer_config.json`, por lo que la trazabilidad del entrenamiento no esta verificada.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, tag `conversational`).
- Especializacion declarada en ciberseguridad defensiva y seguridad de aplicaciones (`cybersecurity`, `appsec`), segun la denominacion `zen7-cyber`.
- Razonamiento de multiples pasos y comportamiento de agente: no documentado en la model card.
- Soporte de tool calling / function calling: no documentado.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles; la card no menciona etiquetas think ni modalidades adicionales.
- Ejecucion optimizada en Apple Silicon mediante MLX, con empaquetado cuantizado (4 y 8 bits) y verficacion de integridad por SHA256SUMS.

## Casos de uso

- Revision de codigo orientada a seguridad: el modelo puede usarse como revisor de pull requests en repositorios con ficheros de configuracion, Dockerfiles y codigo de aplicacion, aprovechando su especializacion declarada en appsec para senalar patrones de riesgo.
- Analisis de configuraciones y despliegues: dado su enfoque en seguridad defensiva, resulta adecuado para revisar manifiestos de Kubernetes, politicas IAM o ficheros de red en busca de exposiciones y permisos excesivos.
- Asistencia en triaje de alertas: integrado en una herramienta local de SOC, el modelo puede resumir y clasificar alertas de seguridad en ingles y proponer hipotesis de investigacion preliminares, manteniendo los datos dentro de un equipo Mac con Apple Silicon.
- Formacion y concienciacion: generacion de explicaciones sobre vulnerabilidades y buenas practicas para materiales internos de seguridad, en un entorno local sin enviar datos a terceros.
- Apoyo a auditores en local: con 31,4 GB de pesos en disco y ejecucion via MLX, encaja en estaciones de trabajo Apple Silicon donde no se permite subir codigo propietario a servicios en la nube.
- Prototipado de analisis de contexto largo: la configuracion declara 1.048.576 posiciones, lo que permite experimentar con volcados de registros o documentos extensos, aunque la propia card advierte de que la calidad de recuperacion sobre esa longitud no esta demostrada.
- Evaluacion de cuantizacion en investigacion: dado su empaquetado mixto 4/8 bits y sus archivos de checksum, es util como caso de estudio para comparar precision y rendimiento de cuantizacion MLX frente al maestro canonico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara expresamente que no acompana ningun informe de benchmarks a los pesos.

## Requisitos de hardware

- Huella en disco de los pesos: 31.391.799.481 bytes en 7 shards safetensors mas 24.549.824 bytes de pesos de recurrencia; total del repositorio 31.416.349.305 bytes en 8 archivos.
- VRAM o memoria unificada estimada: no disponible de forma fiable; el recuento de parametros no esta verificado y el tamano de pesos no debe usarse para inferirla. Como referencia operativa, el paquete completo ocupa 31,4 GB en disco, por lo que la memoria unificada debe cubrir al menos esa cifra mas margen para activaciones y KV cache.
- GPU recomendadas: solo aplicable Apple Silicon, ya que el formato es MLX; no se documenta soporte para CUDA (A100, H100) ni para GPU de consumo NVIDIA en este paquete.
- Cabe en GPU de consumo: no hay datos para GPUs NVIDIA consumer; en equipos Apple Silicon la viabilidad depende de la memoria unificada disponible y no esta documentada.
- Opciones de despliegue: MLX (`library_name: mlx`), usando el paquete tal cual con la libreria MLX de Apple. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; la model card no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zeekay/zen7-cyber-35b-a3b-mlx-4bit (este) | MoE hibrida, 40 capas, 8/256 expertos, MLX 4/8 bits | 1.048.576 posiciones declaradas | Apache-2.0 | Apple Silicon (MLX); 0 descargas, 0 likes |
| zenlm/zen7-cyber-35b-a3b-mlx-4bit | Maestro canonico del que deriva este fork | No disponible en la informacion | Apache-2.0 | No disponible en la informacion |
| zenlm/zen7-35b-a3b | Modelo base declarado del paquete especializado | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos suficientes para comparar rendimiento ni parametros frente a alternativas externas a la familia Zen 7.

## Limitaciones y advertencias

- Discrepancia de integridad: el manifiesto de release (`v20261222-v2g-hardortho-a085`) no coincide con los checksums actuales de `config.json` y `tokenizer_config.json`, lo que impide vincular los archivos publicados con ese sello de release.
- Certificacion de formato emparejado no verificada, segun la propia model card.
- Sin benchmarks: no hay evidencia publicada de rendimiento en tareas de ciberseguridad, codigo o razonamiento.
- Recuento de parametros no verificado: el tamano nominal "35B-A3B" no debe usarse para calcular memoria o latencia.
- Contexto declarado de 1.048.576 posiciones sin garantia de calidad de recuperacion sobre esa longitud, tal y como advierte el autor.
- Solo ingles declarado: no hay soporte documentado para castellano ni otras lenguas.
- Alcance practico: formato MLX exclusivo para Apple Silicon; no utilizable directamente en despliegues CUDA sin conversion, que no esta documentada.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion segun los terminos de la licencia, pero el fork debe conservar avisos y NOTICE; conviene revisar el archivo NOTICE del repo canonico para atribuciones de terceros.
- Riesgo de alucinacion: no documentado por el autor; al ser un modelo especializado en seguridad sin evaluacion publicada, cualquier hallazgo debe verificarse.
- Adopcion nula: 0 descargas y 0 likes en el repositorio, sin evidencia de uso en produccion ni de mantenimiento posterior.
- El paquete es un fork de investigacion personal ("Zach Kelling Research Edition"), no una release oficial soportada de Zen LM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zeekay/zen7-cyber-35b-a3b-mlx-4bit
- Modelo base canonico: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Modelo raiz de la familia: https://huggingface.co/zenlm/zen7-35b-a3b
- Checksums: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Sitio del autor: https://zeekay.io
- Blog del autor: https://blog.zeekay.io
- Perfil de Zach Kelling: https://www.linkedin.com/in/zeekay/
- Perfil de Antje Worring: https://www.linkedin.com/in/antje-worring/
- Paper: no disponible
- Demo: no disponible
