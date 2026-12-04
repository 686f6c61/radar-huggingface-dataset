# UX4567/Kartik-Kundli-AI-3B-v3.0

## Resumen

Kartik-Kundli-AI-3B-v3.0 es un ajuste fino (fine-tuning) de dominio especifico sobre Qwen2.5-3B-Instruct, desarrollado por el usuario UX4567 y orientado a astrologia vedica (jyotish), analisis de cartas natales (kundli) y orientacion astrologica conversacional. El modelo parte de la arquitectura transformer densa de Qwen2.5-3B y se entrena mediante QLoRA con el framework Unsloth, lo que permite un ajuste eficiente en VRAM manteniendo el tokenizador y la ventana de contexto del modelo base.

El modelo resuelve un nicho concreto: conversaciones multi-turno en hindi, ingles e hinglish sobre interpretacion de cartas astrales, con un tono culturalmente adaptado al publico del sur de Asia. Con 3.085.938.688 parametros y licencia Apache 2.0, es un candidato realista para despliegues ligeros en GPU de consumo, aunque su alcance queda limitado a la tarea astrologica y a los idiomas entrenados.

Es relevante ahora porque demuestra el patron habitual de la comunidad: adaptar un modelo base pequeno y bien instruido (Qwen2.5-3B-Instruct) a un dominio vertical mediante LoRA de bajo rango, publicando pesos en safetensors y GGUF. Su adopcion es todavia muy baja (357 descargas, 1 like), por lo que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen2), ajuste fino con QLoRA |
| Parametros totales | 3.085.938.688 (3B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el ejemplo de inferencia usa max_seq_length = 2048 |
| Tipos de cuantizacion | 4-bit (QLoRA durante entrenamiento); pesos en safetensors y GGUF publicados |
| Idiomas soportados | hindi (hi), ingles (en); soporte conversacional hinglish segun el autor |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con atencion por causalidad estandar y sin componentes MoE ni SSM. Sobre esa base se aplica un ajuste fino supervisado con QLoRA en 4 bits usando Unsloth: rango r=8, alpha=16, dropout 0.0 y modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se activa gradient checkpointing para reducir el consumo de VRAM durante el entrenamiento.

El dataset de ajuste consta, segun el autor, de mas de 5.000 pares instruccion-contexto-respuesta curados manualmente en hindi e ingles. No se documenta el numero de tokens de entrenamiento, la composicion exacta del corpus, ni si se aplicaron fases de RLHF o DPO posteriores al SFT. Tampoco se detallan innovaciones tecnicas propias mas alla del uso de los kernels rapidos de Unsloth para acelerar la inferencia.

## Capacidades

- Generacion de texto conversacional multi-turno centrada en astrologia vedica y analisis de cartas natales.
- Interpretacion de datos de nacimiento (nombre, lugar, fecha) y respuesta a preguntas sobre carrera, relaciones o timing astrologico.
- Soporte de hindi, ingles e hinglish en el mismo hilo de conversacion.
- Formato de prompt instruccional heredado de Qwen2.5-Instruct (rol de sistema, contexto y respuesta).
- Capacidad de generacion de codigo, matematicas o razonamiento general: limitada y degradada respecto al modelo base por el ajuste de dominio.
- Tool calling / function calling: no documentado en la model card; no disponible como capacidad garantizada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente astrologico conversacional: el modelo gestiona dialogos multi-turno en hinglish donde el usuario aporta datos de nacimiento y consulta sobre su carta, manteniendo el rol de astrologo vedico definido en el prompt de sistema.
- Generacion de informes de kundli: a partir de un contexto estructurado (nombre, lugar, pregunta), produce lecturas breves y positivas aptas para publicar en webs o apps de astrologia.
- Chatbot de nicho para comunidades del sur de Asia: su combinacion de hindi e ingles lo hace util para atencion en plataformas donde el publico alterna ambos idiomas.
- Prototipado rapido de productos verticales: con 3B parametros y licencia Apache 2.0, sirve para validar una idea de producto astrologico antes de invertir en modelos mayores.
- Educacion y divulgacion: explicar conceptos basicos de jyotish (signos, casas, dashas) en conversaciones guiadas con contexto acotado.
- Despliegue en GPU de consumo: al caber en 4 bits en tarjetas de 8-12 GB, permite demos locales o en servidores modestos con llama.cpp u Ollama usando los GGUF publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en 4 bits, aproximadamente 2-3 GB para los pesos, con 4-6 GB adicionales para KV cache y contexto segun la longitud de secuencia; en fp16, unos 6-7 GB solo para pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion de 4 bits.
- Opciones de despliegue: Unsloth (via FastLanguageModel), llama.cpp, Ollama y servidores compatibles con endpoints (el repo incluye la etiqueta endpoints_compatible); vLLM y TGI no estan documentados para esta variante.
- Latencia y throughput: no disponibles; el autor solo indica que el modelo esta optimizado para inferencia rapida con kernels de Unsloth.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kartik-Kundli-AI-3B-v3.0 | 3B | no disponible (ejemplo a 2048) | Astrologia vedica, hi/en | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3B | 32.768 tokens (segun Qwen) | Instrucciones generales multilingues | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun Qwen) | Instrucciones generales, mas ligero | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128.000 tokens (segun Meta) | Instrucciones generales multilingues | Llama 3.2 Community License | Hugging Face |

El modelo de Kartik se diferencia del resto por su especializacion vertical; en capacidades generales, el Qwen2.5-3B-Instruct original conserva mejor el rendimiento fuera del dominio astrologico y una ventana de contexto documentada mucho mayor.

## Limitaciones y advertencias

- Riesgo alto de alucinacion en contenido astrologico: el modelo puede inventar interpretaciones o datos de carta sin base real; no debe presentarse como asesoramiento profesional.
- Sesgos derivados del dataset curado por el autor: 5.000 pares no documentados pueden introducir sesgos culturales, de genero o de tono no evaluados.
- Degradacion de capacidades generales: el ajuste de dominio puede reducir el rendimiento en codigo, matematicas o razonamiento fuera de la astrologia respecto al modelo base.
- Cobertura linguistica limitada a hindi e ingles; el castellano no esta soportado de forma fiable.
- Ventana de contexto no documentada; el ejemplo de inferencia fija 2048 tokens, muy por debajo de los 32.768 del Qwen2.5 base.
- Adopcion y validacion minimas: 357 descargas y 1 like, sin evaluaciones independientes publicadas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar los pesos y el dataset antes de integrarlo en produccion.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su funcionamiento en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UX4567/Kartik-Kundli-AI-3B-v3.0
- Perfil del autor: https://huggingface.co/UX4567
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct
- Framework de ajuste: https://github.com/unslothai/unsloth
