# TeamUNLa/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-4.48bpw-hb8

## Resumen

Esta ficha describe una conversión al formato ExLlamaV3 (EXL3) del modelo Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, publicada por el equipo TeamUNLa (Comunidad de Sistemas de la Universidad Nacional de Lanús). Se trata de un fine-tune comunitario sin censura sobre una base de la familia Qwen, orientado a ejecución local en equipos de sobremesa con GPU de gama alta para consumidor. La conversión aplica una cuantización no uniforme de 4,48 bits por peso (bpw) con asignación selectiva de precisión por tensor.

El modelo es relevante porque demuestra la viabilidad de ejecutar un modelo denso de escala media (el autor declara 27B parámetros, aunque el recuento real de safetensors es de 9.147.520.384 parámetros) en hardware de consumo con 20 GB de VRAM, manteniendo presumiblemente la calidad en razonamiento y código gracias a la protección de capas críticas a 8 bpw. Es un ejemplo típico de la cadena de valor de la comunidad open source: fine-tune sobre Qwen, entrenamiento multi-etapa y cuantización EXL3 para despliegue local.

La licencia declarada es Apache 2.0, lo que facilita su uso comercial, si bien conviene verificar la licencia del modelo base original de Qwen antes de explotarlo en producción. El modelo soporta inglés y español según los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen, tag qwen3_5; se infiere atención híbrida con capas linear_attn) |
| Parámetros totales | 9.147.520.384 (según safetensors); el autor declara 27B en la model card |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 4,48 bpw (esquema hb8-mb4); capas críticas a 8 bpw, down_proj a 5 bpw, resto a 4 bpw |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3); el repo base contiene safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen (tags qwen3_5 y qwen3_6), con presencia de capas de atención lineal (`linear_attn.out_proj`) que sugieren un diseño híbrido entre atención completa y atención lineal. El modelo base fue entrenado por DavidAU mediante una receta multi-etapa que combina "Cold Fusion", "GAIN Training" y ajuste fino en varias fases, según los tags de la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal de esta variante es la cuantización no uniforme con ExLlamaV3: se asignan 8 bits a `lm_head` y a `linear_attn.out_proj` (capas críticas para la calidad de salida y el razonamiento), 5 bits a `mlp.down_proj` y 4 bits al resto de tensores, alcanzando un promedio efectivo de 4,48 bpw. Esta estrategia busca preservar la calidad en código y razonamiento reduciendo el tamaño a 17 GB de descarga.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas de varios pasos (el autor lo etiqueta como "all use cases").
- Generación de código y asistencia en programación (la cuantización protege `linear_attn.out_proj` y `lm_head` para preservar esta capacidad).
- Capacidad multimodal de entrada imagen-texto según el pipeline `image-text-to-text` del repo (aunque la model card no detalla el soporte de visión).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües limitadas a inglés y español.
- Modo "uncensored": el fine-tune elimina total o parcialmente los filtros de rechazo del modelo base.
- Compatible con endpoints de API estilo OpenAI mediante TabbyAPI.

## Casos de uso

- Asistente de programación local en IDE: desplegado con TabbyAPI como endpoint compatible con OpenAI, el modelo puede integrarse en VS Code u otros IDE para autocompletado y generación de código, aprovechando la protección a 8 bpw de las capas críticas y su encaje en 20 GB de VRAM.
- Chat conversacional de escritorio: con 4,48 bpw y 17 GB de descarga, cabe en GPUs de consumo de gama alta (RTX 4090, 3090) para conversaciones multi-turno sin depender de la nube.
- Procesamiento de documentos en español e inglés: su soporte bilingüe permite resumir, extraer y reescribir textos en ambos idiomas en pipelines locales.
- Generación de contenido creativo sin restricciones: el carácter "uncensored" lo hace adecuado para escritura de ficción, guiones o material que los modelos alineados rechazarían, con la advertencia de revisión humana.
- Prototipado de agentes y automatizaciones: al exponerse como API compatible con OpenAI, puede conectarse a frameworks de agentes existentes para tareas de automatización locales.
- Investigación sobre cuantización: sirve como caso de estudio para evaluar el impacto de la asignación no uniforme de bits por tensor en la calidad de razonamiento y código.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen del equipo, lo que resulta útil para sectores con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima recomendada: 20 GB (el modelo debe residir íntegramente en VRAM).
- Memoria total recomendada (VRAM + RAM): aproximadamente 36 GB, sumando VRAM y cachés de contexto en RAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100. Cabe en GPUs de consumo con al menos 20 GB de VRAM.
- Compatibilidad CUDA: cualquier tarjeta desde la generación GeForce GTX 10 en adelante con VRAM suficiente.
- Compatibilidad ROCm: serie RX 7000 o superior; RX 6800 y superiores de la serie RX 6000 deberían funcionar aunque no fueron probadas.
- GPUs Intel: no soportadas.
- Opciones de despliegue: TabbyAPI (recomendado por el autor, con API compatible con OpenAI), ExLlamaV3. No es compatible con llama.cpp, Ollama ni TGI por el formato EXL3.
- Parámetros de muestreo recomendados: temperature=0,6, top_p=0,95, top_k=20, min_p=0,0, presence_penalty=0,0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (EXL3 4,48 bpw) | 9,1B reales / 27B declarados | No disponible | EXL3 | Apache 2.0 | Hugging Face (343 descargas) |
| Modelo base DavidAU Qwen3.8-27B Heretic | 27B declarados | No disponible | safetensors | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (referencia de la familia) | 7,6B | 32K-128K | safetensors, GGUF, AWQ | Apache 2.0 | Hugging Face, Ollama |
| Llama 3.1 8B Instruct | 8B | 128K | safetensors, GGUF | Llama 3.1 Community | Hugging Face, Ollama |

La comparación con modelos de la familia Qwen y Llama es aproximada, ya que no se dispone de datos de benchmarks para esta variante. La ventaja diferencial de esta conversión es su formato EXL3 optimizado para VRAM de consumo, frente a los formatos GGUF que permiten ejecución parcial en CPU.

## Limitaciones y advertencias

- El recuento real de parámetros (9,1B) difiere notablemente de los 27B declarados en la model card; conviene verificar la arquitectura y el tamaño real antes de dimensionar el hardware.
- El modelo es "uncensored": puede generar contenido ofensivo, ilegal o dañino sin filtros; requiere supervisión humana y políticas de uso claras.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por el ajuste fino comunitario y la cuantización agresiva.
- La cuantización a 4,48 bpw puede degradar la calidad en tareas complejas de razonamiento y matemáticas frente al modelo en precisión completa.
- Solo soporta inglés y español; el rendimiento en otros idiomas no está garantizado.
- No es compatible con llama.cpp, Ollama ni TGI; requiere ExLlamaV3 o TabbyAPI, lo que limita las opciones de despliegue.
- No soporta GPUs Intel y tiene compatibilidad ROCm parcial (series RX 6000 no probadas).
- La licencia Apache 2.0 declarada debe contrastarse con la licencia del modelo base original de Qwen para uso comercial.
- El proyecto es una conversión comunitaria independiente sin garantías de soporte ni mantenimiento.
- La fecha de creación (2026) y la nomenclatura de versión (Qwen3.8) no corresponden a versiones oficiales conocidas de Qwen; conviene tratar la información de la model card con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TeamUNLa/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-4.48bpw-hb8
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Índice de modelos de TeamUNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
- TabbyAPI (servidor compatible con OpenAI): https://github.com/theroyallab/tabbyAPI
