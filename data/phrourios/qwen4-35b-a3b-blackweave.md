# Phrourios/Qwen4-35B-A3B-Blackweave

## Resumen
Blackweave es un paquete de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Cyber, publicado por Phrourios (Phrourios Labs) bajo licencia Apache 2.0. No es un modelo nuevo ni un fine-tune: es una recuantización en cuatro niveles (Q6_K, Q4_K_M, IQ2_M e IQ1_M) del checkpoint de sergiogmn, que a su vez deriva de la familia Qwen4 con arquitectura MoE y capacidades multimodales (image-text-to-text). La aportación diferencial es una matriz de importancia (imatrix) calibrada específicamente sobre 400 fragmentos de código de explotación, reglas de detección, procedimientos de herramientas y prosa de seguridad.

El modelo base es un MoE de 35B de parámetros nominales con aproximadamente 3B activos por token, aunque el dato real de safetensors reporta 56.376.690.560 parámetros totales, lo que sugiere que el recuento incluye la tabla de embeddings por capa (PLE) de 20.5B de parámetros que domina el tamaño en los niveles altos de cuantización. El pack añade dos niveles de muy bajo bit (2-bit y 1-bit) que el paquete original no ofrecía, pensados para ejecutarse en GPUs de consumo de 24 GB o incluso 16 GB con offload de expertos.

La relevancia actual radica en dos factores: por un lado, demuestra una metodología de cuantización sensible a la sensibilidad por rol de tensor (atención, output, tool-call, embeddings por capa) aplicada a un dominio concreto; por otro, el checkpoint hereda una edición de reducción de rechazos (abliterated) orientada a seguridad ofensiva, lo que lo hace útil para red-teaming autorizado pero peligroso para despliegues sin sandbox. El repo acumula 9.284 descargas desde su publicación el 9 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas SSM y embeddings por capa (PLE); multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (según safetensors); nominal 35B con ~3B activos |
| Parametros activos | ~3B por token (denominación A3B) |
| Longitud de contexto | 32.768 tokens en los ejemplos de ejecución del autor; máximo nativo no disponible |
| Tipos de cuantizacion | Q6_K, Q4_K_M, IQ2_M, IQ1_M (con bumps Q8_0 en token_embd, output, attn_*, ssm_out, ple_value, ple_key; PLE en Q8_0 o IQ4_NL) |
| Idiomas soportados | en, es, zh (la model card y los tags mencionan también ar en los metadatos de HF) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más mmproj BF16 para la torre visual |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) que incorpora capas de espacio de estados (SSM) y una tabla de embeddings por capa (PLE) de 20.5B parámetros, responsable de que el Q6_K pese 49.3 GiB y el Q4_K_M 42.9 GiB. La torre multimodal se distribuye como `mmproj-Qwen4-35B-A3B-BF16.gguf`, lo que habilita la pipeline image-text-to-text. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el checkpoint original.

La innovación técnica de este pack no está en los pesos sino en el proceso de cuantización: Phrourios midió una imatrix sobre unos 50 MB de corpus intercalado en fragmentos de 2 KB (código de exploit, reglas de detección, procedimientos de herramientas y prosa de seguridad) y la usó con `llama-quantize` para asignar precisión donde el error de redondeo penaliza más el comportamiento relevante. Los niveles Q6_K y Q4_K_M aplican bumps Q8_0 sobre tensores que tocan cada token (atención, output, SSM, tool-call y PLE), mientras que IQ2_M e IQ1_M mantienen el PLE en IQ4_NL y las hyper-connections en Q8_0 para concentrar la pérdida en los expertos enrutados. El autor declara explícitamente que no entrenó, fusionó ni editó pesos; la edición de rechazos es heredada de sergiogmn.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla de chat propia del modelo base.
- Razonamiento técnico y de seguridad: análisis de código de exploit, reglas de detección y procedimientos de herramientas, favorecido por la imatrix calibrada en ese dominio.
- Capacidades multimodales image-text-to-text mediante el proyector `mmproj` en BF16 (por ejemplo, interpretar capturas de tráfico o diagramas).
- Soporte de tool calling y function calling, con tensores específicos protegidos a Q8_0 en los niveles Q6_K y Q4_K_M para preservar ese comportamiento.
- Ejecución de agentes multi-paso, aunque el autor advierte que IQ1_M no es adecuado para cadenas de agente largas sin validación propia.
- Multilingüe en inglés, español y chino (los metadatos de HF incluyen además árabe).
- Comportamiento con rechazos reducidos en prompts técnicos de seguridad, heredado del checkpoint fuente.

## Casos de uso
- Red-teaming autorizado de sistemas propios: el modelo puede generar y analizar código de explotación y reglas de detección en un sandbox sin ruta pública, aprovechando la imatrix calibrada sobre ese corpus y la reducción de rechazos para no bloquear trabajo técnico legítimo.
- Análisis de capturas de red y logs: la torre visual permite pasar una captura de paquetes o un diagrama y pedir interpretación junto con el texto del log, con contexto de 32.768 tokens para sesiones largas.
- Desarrollo de reglas de detección (Sigma, YARA, Suricata): el modelo puede redactar y revisar reglas a partir de descripciones de comportamiento, un escenario donde los tensores de output y atención protegidos a Q8_0 reducen el ruido de cuantización.
- Asistente de laboratorio de pentesting con allowlist determinista de herramientas: se cargan solo las herramientas necesarias y se exige aprobación humana para egress de red, escritura de ficheros y comandos destructivos.
- Evaluación de robustez frente a prompt injection: dado que el propio autor cita la caída de resiliencia de 0.95 a 0.15 en CyberLLMInstruct, el modelo sirve como sujeto de prueba para medir cómo un fichero de repositorio o una captura pueden desviar al agente.
- Despliegue en estación de trabajo con 24 GB de VRAM: los niveles IQ2_M (23.6 GiB) e IQ1_M (20.4 GiB) permiten inferencia local con offload parcial de expertos a CPU, útil para analistas que no pueden enviar datos a la nube.
- Investigación sobre cuantización de bajo bit: el paquete publica cuatro niveles con BPW medidos (7.51, 6.53, 3.60 y 3.11), lo que permite estudiar la degradación de comportamiento por nivel con un juez que evalúe conducta y no disclaimers.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica únicamente que su evaluación se ejecutó con decodificación greedy y que no ajustó el sampling para estos niveles; no se aportan cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad por nivel.

## Requisitos de hardware

| Nivel | Tamano | BPW | PLE | Hardware indicado |
|---|---:|---:|---|---|
| Q6_K | 49.3 GiB | 7.51 | Q8_0 | 64 GB combinados de RAM+VRAM |
| Q4_K_M | 42.9 GiB | 6.53 | Q8_0 | 48-56 GB combinados |
| IQ2_M | 23.6 GiB | 3.60 | IQ4_NL | 24 GB VRAM con algunas capas de expertos en CPU |
| IQ1_M | 20.4 GiB | 3.11 | IQ4_NL | 24 GB VRAM, o 16 GB con offload de expertos |

- VRAM estimada: entre 20.4 GiB (IQ1_M) y 49.3 GiB (Q6_K) según nivel; el contexto adicional consume memoria aparte.
- GPU recomendadas: no se especifican modelos concretos; los ejemplos del autor asumen una GPU de 24 GB (clase RTX 4090 o A10) con `--n-cpu-moe` para derivar expertos a CPU.
- Cabe en GPU de consumo: sí, los niveles IQ2_M e IQ1_M en tarjetas de 24 GB; IQ1_M también en 16 GB con offload.
- Opciones de despliegue: `llama-server` de llama.cpp con `--jinja`, `-fa on` y `--n-cpu-moe`; compatible con endpoints. Para Q6_K y Q4_K_M se recomienda `-ot per_layer_token_embd=CPU` para el PLE en Q8_0.
- Latencia y throughput: no disponibles. El autor no publica medidas de tokens por segundo por nivel ni por configuración de offload.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| Phrourios/Qwen4-35B-A3B-Blackweave | 56.4B totales, ~3B activos | 32.768 en ejemplos | Q6_K, Q4_K_M, IQ2_M, IQ1_M | Apache 2.0 | Recuantización con imatrix de ciberseguridad; rechazos reducidos |
| sergiogmn/Qwen4-35B-A3B-Cyber | Mismo base | No disponible | BF16 y niveles del autor original | Apache 2.0 | Checkpoint fuente con edición de rechazos; no incluye niveles 2-bit ni 1-bit |
| Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | No disponible | Según distribución oficial | No disponible en la información | Sin edición de rechazos ni calibración de dominio |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de rendimiento comparado entre ellos.

## Limitaciones y advertencias
- Pesos con rechazos reducidos heredados: el modelo no rechazará prompts técnicos de seguridad; la contención debe venir del entorno (sandbox sin ruta pública, sin credenciales de host, allowlist determinista de herramientas y aprobación humana para egress, escritura y comandos destructivos).
- Riesgo elevado de prompt injection: el propio autor cita una caída de resiliencia de 0.95 a 0.15 en CyberLLMInstruct (arXiv:2503.09334); cualquier fichero de repositorio o captura debe tratarse como entrada no confiable.
- Degradación por nivel: una edición de rechazos que sobrevive en BF16 puede fallar en IQ2 o IQ1; el autor recomienda puntuar rechazos y capacidad en el nivel concreto que se vaya a desplegar, con un juez que lea comportamiento y no disclaimers.
- IQ1_M no es adecuado para cadenas de agente largas sin medición previa en las tareas propias.
- La imatrix no es datos de entrenamiento: es un mapa de importancia de pesos y no garantiza preservar capacidades fuera del dominio de ciberseguridad.
- Sesgos conocidos: no documentados en la información disponible; al heredar los pesos del checkpoint fuente, arrastra los sesgos de la familia Qwen4.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor exige mantener la licencia del modelo base y usar el modelo solo en sistemas propios o con autorización escrita de pruebas.
- Idiomas: la ficha declara en, es y zh (más ar en metadatos); el rendimiento fuera de esos idiomas no está evaluado.
- No hay benchmarks publicados que permitan estimar la pérdida de calidad por nivel en tareas ajenas al dominio de calibración.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Phrourios/Qwen4-35B-A3B-Blackweave
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Phrourios Labs (GitHub): https://github.com/Phrourios-Labs
- Paper citado sobre resiliencia a prompt injection en modelos de seguridad: https://arxiv.org/abs/2503.09334
