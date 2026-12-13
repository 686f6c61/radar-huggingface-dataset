# SadikNawazAI/sadik-ai-1.5b-gguf

## Resumen

SadikAI 1.5B es un paquete GGUF publicado por Sadik Nawaz bajo el identificador `SadikNawazAI/sadik-ai-1.5b-gguf`. No se trata de un modelo entrenado desde cero: el propio autor lo declara explícitamente como una cuantización Q4_K_M sin modificar de Qwen2.5-Coder-1.5B-Instruct, desarrollado por Alibaba Cloud y distribuido con licencia Apache-2.0. El valor del repositorio es, por tanto, de empaquetado y distribución: ofrece los pesos en formato listo para Ollama, LM Studio y llama.cpp, junto con un Modelfile, un `docker-compose.yml` con Open WebUI y un cuaderno de Colab.

El modelo subyacente es un transformer denso decoder-only de la familia Qwen2, con 1.543.714.304 parámetros totales y una ventana de contexto nativa de 32.768 tokens. Está especializado en generación de código y texto conversacional, con soporte principal de inglés y lenguajes de programación. Su tamaño reducido permite ejecutarlo en CPU y en GPUs de consumo, lo que lo convierte en una opción práctica para asistentes de código locales, prototipado rápido y entornos sin conectividad.

La relevancia de esta ficha radica en la transparencia con la que el autor etiqueta el artefacto: no hay fine-tuning, destilación ni poda, y el modelo from-scratch del proyecto (SadikAI Medium, 7,9 M de parámetros) es una iniciativa separada. Quien evalúe este repositorio debe entenderlo como una distribución empaquetada de Qwen2.5-Coder-1.5B-Instruct, no como un modelo nuevo con capacidades propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso, decoder-only) |
| Parámetros totales | 1.543.714.304 (1,5B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 4.096 tokens usados en las pruebas locales |
| Tipos de cuantización | Q4_K_M (única publicada en el repo) |
| Idiomas soportados | inglés y código (según etiquetas del autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `sadik-ai-1.5b-Q4_K_M.gguf`, 986.048.576 bytes / 940 MiB) |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a Qwen2.5-Coder-1.5B-Instruct: un transformer denso decoder-only de la familia Qwen2, con atención causal estándar y sin componentes MoE ni híbridos SSM. El autor no aporta detalles sobre el dataset de entrenamiento, el número de tokens vistos ni las fases de alineación (RLHF/DPO) del modelo base, y remite implícitamente a la model card de Qwen para esa información. Lo que sí documenta es el proceso de empaquetado: cuantización Q4_K_M de los pesos originales, generación de un Modelfile con la plantilla de chat de Qwen, un `docker-compose.yml` que combina llama.cpp con Open WebUI y un cuaderno de Colab para ejecución en CPU o T4.

No hay innovaciones técnicas propias en este repositorio: no se aplicó fine-tuning, destilación, poda ni modificación de pesos. La única contribución técnica es la verificación de que el GGUF carga y responde en Ollama 0.40.21 sobre Windows en CPU, y la medición de velocidad en un equipo concreto (Intel Core i5-6500T, 4 núcleos, 16 GB de RAM, sin GPU): 6,9 tokens por segundo para una respuesta de código de 120 tokens, con 4,6 segundos de carga en frío. También se documenta una ruta experimental con vLLM mediante el plugin `vllm-gguf-plugin`, aunque el autor advierte que ese fichero Q4_K_M concreto no se ha probado en GPU con vLLM.

## Capacidades

- Generación de código en múltiples lenguajes de programación, heredada de Qwen2.5-Coder-1.5B-Instruct.
- Generación de texto conversacional multi-turno con plantilla de chat Qwen.
- Razonamiento básico y resolución de problemas de programación de complejidad baja o media.
- Respuesta a instrucciones en inglés; el soporte de otros idiomas naturales no está garantizado por el autor.
- Compatibilidad con endpoints OpenAI a través de Ollama (`http://localhost:11434/v1`) y llama.cpp (`http://localhost:8080/v1`).
- Integración con runtimes GGUF: Ollama, LM Studio, Jan, GPT4All, koboldcpp y llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente de código local sin conexión: el GGUF de 940 MiB se carga en unos 1,2 GB de RAM en CPU, lo que permite autocompletar y explicar fragmentos de código en portátiles modestos o entornos air-gapped.
- Prototipado rápido de pipelines de generación de código: al exponer una API compatible con OpenAI desde Ollama o llama.cpp, se puede integrar en scripts de Python con el SDK de OpenAI sin cambiar el código de la aplicación.
- Enseñanza de programación: el modelo puede generar ejemplos, explicar funciones y proponer ejercicios en inglés, con latencia aceptable (6,9 tok/s en CPU de cuatro núcleos) para uso interactivo no intensivo.
- Automatización de tareas de refactorización sencilla: dada su ventana nativa de 32.768 tokens, puede procesar ficheros de código de tamaño medio si se configura el contexto adecuadamente en llama.cpp u Ollama.
- Despliegue en Docker con interfaz web: el `docker-compose.yml` incluido levanta llama.cpp más Open WebUI en `localhost:3000`, útil para demos internas o entornos de evaluación de equipo.
- Base para experimentos de cuantización y benchmarking de runtimes: al ser un Q4_K_M reproducible con checksum SHA-256 publicado, sirve para comparar throughput entre Ollama, llama.cpp y vLLM en hardware distinto.
- Chat de soporte técnico sobre código en inglés: con contexto de 4.096 tokens configurado, puede mantener conversaciones multi-turno sobre errores, APIs y fragmentos de código concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una medición de velocidad en un equipo concreto: 6,9 tokens por segundo con Ollama 0.40.16 en CPU (Intel Core i5-6500T, 4 núcleos, 16 GB de RAM), contexto de 4.096 tokens y una respuesta de 120 tokens, con 4,6 segundos de carga en frío. No hay datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el autor reporta unos 1,2 GB de RAM cargados con Ollama en Q4_K_M.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con al menos 2 GB de VRAM libre debería poder alojar el GGUF Q4_K_M, aunque no se han publicado pruebas en GPU.
- Cabe en GPU de consumo: sí, por tamaño (940 MiB en disco, ~1,2 GB en memoria); no hay mediciones publicadas en RTX 4090, RTX 3060 u otras.
- Opciones de despliegue: Ollama (probado), llama.cpp (probado), LM Studio, Jan, GPT4All, koboldcpp, Docker con llama.cpp + Open WebUI, y vLLM con `vllm-gguf-plugin` (experimental, no probado en GPU por el autor).
- Latencia y throughput: 6,9 tok/s en CPU Intel Core i5-6500T con Ollama 0.40.16; el autor indica que en Apple Silicon o CPU x86 modernas la velocidad será mayor, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SadikAI 1.5B (este repo) | 1,5B | 32.768 tokens nativos | Q4_K_M | Apache-2.0 | GGUF en HF, Ollama, LM Studio |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 tokens | safetensors originales y múltiples GGUF de terceros | Apache-2.0 | HF, vLLM, TGI, llama.cpp |
| Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens | safetensors y GGUF | Apache-2.0 | HF, vLLM, TGI, llama.cpp |
| SadikAI Medium (from-scratch del mismo autor) | 7,9M | no disponible | no disponible | no disponible | HF |

La comparación relevante es con el modelo base: SadikAI 1.5B no añade capacidades sobre Qwen2.5-Coder-1.5B-Instruct, solo una cuantización Q4_K_M empaquetada y probada en Ollama. Frente a Qwen2.5-Coder-7B-Instruct, este modelo es aproximadamente 4,6 veces más pequeño y cabe en hardware mucho más modesto, a costa de menor calidad en tareas de código complejas (no hay benchmarks publicados que cuantifiquen esa diferencia en este repositorio).

## Limitaciones y advertencias

- No es un modelo nuevo: es una cuantización Q4_K_M sin modificar de Qwen2.5-Coder-1.5B-Instruct; las capacidades y limitaciones son las del modelo base.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales en safetensors; no se han publicado evaluaciones de esa degradación.
- Idiomas: el autor solo declara inglés y código; el rendimiento en castellano u otros idiomas naturales no está garantizado.
- Contexto: aunque el modelo soporta 32.768 tokens nativos, las pruebas del autor usan 4.096 tokens; no hay validación publicada del comportamiento en contextos largos con esta cuantización.
- Sin soporte documentado de tool calling, function calling ni agentes multi-paso; no debe asumirse su disponibilidad en producción.
- Riesgo de alucinación inherente a un modelo de 1,5B, especialmente en código sobre APIs poco comunes o bibliotecas recientes.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de atribución a Alibaba Cloud como autor original de los pesos, tal como indica el fichero NOTICE del repositorio.
- La ruta vLLM es experimental y no fue probada por el autor en GPU con este fichero concreto; para producción se recomienda Ollama o llama.cpp, que son las rutas verificadas.
- El repositorio tiene 0 likes y 588 descargas en el momento de la consulta, lo que refleja una adopción muy limitada y ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-1.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Demo en vivo (Space): https://huggingface.co/spaces/SadikNawazAI/sadik-ai
- Colección de modelos SADIK AI: https://huggingface.co/collections/SadikNawazAI/sadik-ai-portable-local-models-6b1a5e75bf53a610288ea1ad
- Cuaderno de Colab: https://huggingface.co/SadikNawazAI/sadik-ai-1.5b-gguf/blob/main/SadikAI_1.5B_Colab.ipynb
- Modelo from-scratch del autor: https://huggingface.co/SadikNawazAI/sadik-ai-medium-multilingual
- Chat en vivo: https://sadik.totalh.net/pages/ai.html
