# sky2274/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, un transformer de tipo mixture-of-experts (MoE) con 35B parámetros nominales y 3B activos por token, al que se le han eliminado los mecanismos de rechazo (refusals) mediante el adaptador Uncensored 1.8 del equipo Atomic Chat. El resultado es un modelo conversacional sin filtros de seguridad alineados, empaquetado para llama.cpp con el método de cuantización GSQ-RCO de ISTA-DASLab. El autor del repositorio es sky2274 y el modelo base es Qwen/Qwen4-35B-A3B.

La relevancia de esta ficha radica en dos frentes. Por un lado, documenta una técnica de cuantización experimental (RCO, con asignación de bits por tensor, y GSQ, con re-redondeo de filas de la capa de salida) que reduce el tamaño del archivo IQ3_S de 31,09 GB a 28,13 GB y mejora la velocidad de decodificación un 5 % en H100 (un 7,7 % con MTP), manteniendo MMLU dentro del ruido estadístico. Por otro, ilustra el fenómeno de los modelos «abliterated» o sin censura, que eliminan la capa de rechazo del modelo original y trasladan al usuario toda la responsabilidad sobre el uso.

El modelo conserva las capacidades del Qwen4-35B-A3B original: contexto de 262K tokens, razonamiento y tool calling. La licencia declarada es Apache 2.0, aunque la modificación de pesos y la eliminación de salvaguardas plantean dudas razonables sobre su idoneidad en producción. El repositorio ocupa 255,1 GB e incluye múltiples archivos de cuantización entre IQ1_S y IQ3_S, además de los pilotos GSQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); 35B nominales segun nomenclatura |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens (262K), segun la model card |
| Tipos de cuantizacion | IQ1_S, IQ2_S, IQ3_XXS, IQ3_S, Q2_K_XL; variantes RCO-layout-control y GSQ-head-pilot |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 35B parámetros nominales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a retener la capacidad de uno mucho mayor. La model card no detalla la composición del dataset de entrenamiento original ni si hubo RLHF o DPO; esa información correspondería a la ficha del modelo base. Sobre esa base, el equipo Atomic Chat aplicó su adaptador Uncensored 1.8, que elimina los comportamientos de rechazo fusionando los pesos del adaptador en el modelo original.

La innovación técnica de este repositorio es la cuantización. El método RCO (referenciado en el paper arXiv:2605.00649) asigna bits por tensor en lugar de usar una disposición fija, lo que reduce el archivo IQ3_S de 31,09 GB a 28,13 GB. El método GSQ (arXiv:2604.18556) es un extra experimental que re-redondea 3.317 filas de la capa de salida; segun las pruebas del autor, no aporta mejora (mismo MMLU, KL ligeramente superior y menor velocidad), por lo que recomienda usar los archivos RCO. Todos los archivos incluyen la tabla n-gram IQ4_NL y la cabeza MTP (multi-token prediction) integradas, lo que permite decodificación especulativa con ganancias de velocidad de entre el 2 % y el 15 % segun el archivo.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262K tokens.
- Razonamiento (reasoning) y tool calling, segun la model card del proveedor.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base las tendría, pero no se detallan).
- Decodificación especulativa mediante cabeza MTP integrada en todos los archivos GGUF.
- Comportamiento sin rechazos (uncensored): el modelo no aplica las salvaguardas de alineación del Qwen4 original.
- Compatibilidad con endpoints de API (tag `endpoints_compatible`) y despliegue en llama.cpp.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un MoE de 35B cuando se eliminan sus rechazos, comparando respuestas con el Qwen4 original en conjuntos de prompts sensibles.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas que el modelo base rechazaría, aprovechando el contexto de 262K para mantener coherencia en obras largas.
- Despliegue local en hardware de gama alta: los archivos IQ3_S de 28,13 GB caben en GPUs de 40-48 GB (A100 40 GB, RTX 6000 Ada) y permiten inferencia privada sin depender de APIs externas.
- Evaluación de técnicas de cuantización: el repositorio incluye pares RCO/GSQ con métricas de KL y MMLU, útil para reproducir los papers de ISTA-DASLab y comparar métodos de asignación de bits.
- Prototipado de asistentes conversacionales con tool calling: la cabeza MTP y el soporte de function calling permiten construir agentes que encadenan llamadas a herramientas con latencia reducida.
- Servicio de API gestionado: AI/ML API ofrece el modelo como `aimlapi/qwen4-35b-a3b-uncensored` con 262K de contexto, gratuito hasta el 10 de diciembre de 2026 y después a 0,12 USD por millón de tokens de entrada y 0,90 USD por millón de salida.

## Benchmarks y rendimiento

Los datos publicados por el autor se limitan a MMLU sobre 200 preguntas, KL respecto al modelo original y velocidad de decodificación. No hay resultados de HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Archivo | Tamano (GB) | MMLU / 200 | KL | Tok/s sin MTP | Tok/s con MTP | Hardware |
|---|---:|---:|---:|---:|---:|---|
| Stock (release anterior) | 31,09 | 142 | no disponible | 123,9 | 126,6 | H100 PCIe 80 GB |
| IQ3_S RCO layout | 28,13 | 145 | 0,206 | 130,1 | 136,4 | H100 PCIe 80 GB |
| IQ3_S GSQ head pilot | 28,13 | 145 | no disponible (superior a RCO) | 125,8 | 135,1 | H100 PCIe 80 GB |
| IQ2_S RCO | 24,91 | 145 | 0,36221 | 108,0 | 116,2 | A100 SXM4 40 GB |
| IQ2_S GSQ | 24,91 | 144 | 0,36240 | 108,1 | 116,0 | A100 SXM4 40 GB |
| IQ3_XXS RCO | 27,06 | 136 | 0,24115 | 106,0 | 121,7 | A100 SXM4 40 GB |
| IQ3_XXS GSQ | 27,06 | 136 | 0,24122 | 106,2 | 121,3 | A100 SXM4 40 GB |
| Q2_K_XL RCO | 25,98 | 142 | 0,29754 | 106,8 | 121,5 | A100 SXM4 40 GB |
| Q2_K_XL GSQ | 25,98 | 142 | 0,29766 | 106,9 | 124,4 | A100 SXM4 40 GB |
| IQ1_S RCO | 21,48 | 99 | 0,94056 | 113,0 | 116,9 | A100 SXM4 40 GB |
| IQ1_S GSQ | 21,48 | 98 | 0,94074 | 113,1 | 117,8 | A100 SXM4 40 GB |

Notas del autor: la coincidencia top-1 de tokens con el Qwen original cae del 86,66 % al 83,97 % y el KL sube de 0,141 a 0,206 al pasar del stock al RCO. El autor advierte que 145 frente a 142 aciertos está dentro del ruido de muestreo. El azar puntuaría alrededor de 50 de 200.

## Requisitos de hardware

- VRAM estimada: el archivo más pequeño (IQ1_S) ocupa 21,48 GB en disco; el recomendado (IQ3_S RCO) ocupa 28,13 GB. A estos tamaños hay que sumar la caché KV para el contexto, que con 262K tokens puede ser considerable segun la configuración de llama.cpp.
- GPU recomendadas: H100 PCIe 80 GB (mediciones del autor), A100 SXM4 40 GB (mediciones de los archivos pequeños), y por tamaño, cualquier GPU con 32-48 GB de VRAM para los archivos IQ3_S.
- GPU de consumo: los archivos IQ1_S (21,48 GB) e IQ2_S (24,91 GB) podrían caber en una RTX 4090 de 24 GB solo el IQ1_S, y con riesgo de desbordamiento a RAM; el IQ2_S excede los 24 GB. Para el IQ3_S se necesita una GPU de 32 GB o superior (RTX 5090, A6000, etc.).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y cualquier frontend compatible con GGUF. No se menciona soporte de vLLM ni TGI para estos archivos.
- Latencia y throughput: 130,1 tok/s sin MTP y 136,4 tok/s con MTP en H100 PCIe 80 GB para el IQ3_S RCO; 108,0 y 116,2 tok/s en A100 SXM4 40 GB para el IQ2_S RCO. Los archivos IQ1_S alcanzan 113,0 y 116,9 tok/s en A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (IQ3_S RCO) | 35B MoE / 3B activos | 262K | 145 | Apache 2.0 | GGUF en HF y API AI/ML |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (stock) | 35B MoE / 3B activos | 262K (segun base) | 142 | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base original) | 35B MoE / 3B activos | 262K | no disponible | Apache 2.0 | HF, APIs oficiales |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B MoE / 3B activos | 262K (segun base) | no disponible | Apache 2.0 | GGUF en HF |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye datos de benchmarks de modelos de otros fabricantes. El Qwen4 original conserva las salvaguardas de alineación, mientras que las variantes Uncensored las eliminan.

## Limitaciones y advertencias

- Eliminación de salvaguardas: el adaptador Uncensored 1.8 suprime los rechazos del modelo base, por lo que puede generar contenido dañino, ilegal o inseguro sin advertir. No es apto para aplicaciones de cara al público sin capas de moderación externas.
- Deriva respecto al original: la coincidencia top-1 de tokens cae del 86,66 % al 83,97 % y el KL sube de 0,141 a 0,206 en el archivo RCO, lo que indica una degradación medible de la fidelidad al modelo de referencia.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; como todo modelo generativo, puede inventar hechos, y la cuantización agresiva (IQ1_S baja a 99/200 en MMLU) incrementa este riesgo.
- Idiomas: no se detallan los idiomas soportados; no hay garantía de calidad fuera del inglés y el chino del modelo base.
- Licencia: aunque se declara Apache 2.0, la modificación de pesos y la eliminación de alineación pueden entrar en conflicto con los términos de uso del modelo base original; conviene revisar las condiciones de Qwen antes de un uso comercial.
- Formato GGUF exclusivamente: no hay safetensors ni pesos completos en este repositorio, lo que limita el fine-tuning y obliga a usar llama.cpp u Ollama.
- GSQ no recomendado: el propio autor indica que los archivos GSQ no aportan mejora y recomienda los RCO.
- Repositorio de 255,1 GB: descargar el conjunto completo es costoso; conviene bajar solo el archivo necesario.
- Sin tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de las métricas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sky2274/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF stock de Atomic Chat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Paper RCO: https://arxiv.org/abs/2605.00649
- Paper GSQ: https://arxiv.org/abs/2604.18556
- API AI/ML: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Documentación AI/ML API: https://docs.aimlapi.com
- Discord de AI/ML API: https://discord.gg/pnv9K7D3Dg
- X de AI/ML API: https://x.com/aimlapi
