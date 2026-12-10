# PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA

## Resumen

El modelo `PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA` es un adaptador LoRA de reconocimiento automático del habla (ASR) en coreano, especializado en habla disártrica, desarrollado por el usuario PL-HFT. Se construye sobre el modelo base `Qwen/Qwen3-ASR-0.6B-hf`, que combina un LLM Qwen3 de 0.6B parámetros con un codificador de audio AuT. El adaptador se entrena sobre un corpus combinado de habla disártrica y habla típica coreana, con el objetivo de evitar el deterioro que sufre el modelo base cuando se ajusta únicamente con habla patológica.

La motivación declarada por el autor es concreta: el ajuste fino exclusivo sobre habla disártrica degrada gravemente el rendimiento en habla típica (de 4,63 % a 15,01 % de CER en ajuste completo, y de 4,63 % a 8,02 % en LoRA solo con disártrica). El entrenamiento conjunto durante una época elimina ese compromiso entre dominios, reduciendo simultáneamente el CER en habla disártrica (de 4,26 % a 0,79 %) y en habla típica (de 4,63 % a 1,97 %).

El adaptador tiene 46,5 millones de parámetros entrenables sobre un total de 829 millones (5,62 %), con rango LoRA de 64 y 250 módulos objetivo. Es relevante para aplicaciones de accesibilidad y transcripción clínica en coreano, un nicho con pocos recursos abiertos y donde los sistemas ASR comerciales suelen fallar con habla patológica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre Qwen3-ASR (LLM Qwen3-0.6B + codificador de audio AuT) |
| Parámetros totales | 828.989.440 (modelo base completo) |
| Parámetros activos | 46.563.328 entrenables en el adaptador (5,6169 %) |
| Longitud de contexto | No disponible (segmentos de audio de hasta 29,5 s) |
| Tipos de cuantización | GGUF disponible en repositorio separado (`PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF`) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-ASR-0.6B-hf`, un modelo multimodal que acopla un LLM Qwen3 de 0,6B parámetros con un codificador de audio AuT bajo la clase `Qwen3ASRForConditionalGeneration`. La configuración LoRA usa rango 64, `lora_alpha` de 128, dropout de 0,05 y `bias="none"`, con módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, alcanzando 250 módulos coincidentes.

El entrenamiento es un SFT con plantilla de chat donde la salida del asistente sigue el formato `language Korean<asr_text>{transcript}`. Se realiza una única época sobre el perfil `combine` del proyecto PL-HFT, que mezcla habla disártrica (AI-Hub 013) y habla típica (AI-Hub 109). El contrato de audio exige 16 kHz mono y segmentos de duración menor o igual a 29,5 s. Requiere `transformers >= 5.13.0` (la configuración guardada usa 5.20.2) y `peft >= 0.14.0`.

## Capacidades

- Reconocimiento automático del habla en coreano, con especial énfasis en habla disártrica.
- Transcripción de habla típica coreana sin degradación significativa respecto al modelo base.
- Manejo de audio mono a 16 kHz con segmentos de hasta 29,5 s.
- Salida con prefijo de idioma (`language Korean<asr_text>...`) que debe filtrarse tras la etiqueta `asr_text`.
- Integración con el ecosistema Transformers y PEFT mediante `PeftModel`.
- Distribución cuantizada en GGUF para `transcribe.cpp`.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción clínica de habla disártrica: el adaptador reduce el CER al 0,79 % en el conjunto de prueba de disártrica (AI-Hub 013), lo que lo hace adecuado para documentación médica de pacientes con trastornos del habla.
- Accesibilidad y comunicación aumentativa: permite convertir voz con disartria en texto para sistemas de dictado o interfaces de comunicación asistida, con un CER bajo en el dominio objetivo.
- Subtitulado de contenido coreano general: mantiene un CER del 1,97 % en habla típica (AI-Hub 109), por lo que sirve para transcripción de audio estándar sin recurrir a dos modelos distintos.
- Sistemas de dictado en entornos con hablantes mixtos: al no degradarse en habla típica, un único despliegue cubre tanto pacientes como personal sanitario o familiares.
- Investigación en ASR clínico: el adaptador y sus métricas publicadas permiten reproducir y comparar experimentos sobre corpus AI-Hub 013 y 109.
- Despliegue en dispositivos con recursos limitados: con 0,6B parámetros y una versión GGUF, puede ejecutarse en CPU o GPU de gama baja para transcripción local sin enviar audio a la nube.
- Evaluación comparativa de estrategias de ajuste: el autor documenta el compromiso entre dominios (ajuste completo, LoRA solo disártrica, LoRA combinada), lo que resulta útil como referencia metodológica en proyectos de adaptación de ASR.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre conjuntos de prueba coreanos:

| Conjunto de prueba | Muestras (N) | CER (%) | WER (%) |
|---|---|---|---|
| Combinado disártrica + típica (AI-Hub 013 + 109) | 38.599 | 1,51 | 5,70 |
| Disártrica (AI-Hub 013) | 15.495 | 0,79 | 1,98 |
| Típica (AI-Hub 109) | 23.104 | 1,97 | 8,02 |
| Externo de conferencias coreanas (AI-Hub 71627) | 10.000 | 13,11 | 32,03 |

El autor reporta además las cifras del modelo base y de estrategias alternativas: CER de 4,26 % en disártrica y 4,63 % en típica para el modelo base; 0,79 % y 8,02 % con LoRA solo disártrica; y 0,79 % y 15,01 % con ajuste completo solo disártrica. El adaptador combinado logra 0,79 % y 1,97 % respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0,6B parámetros (unos 1,7 GB en bf16), por lo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060 o superiores son suficientes. A100 o H100 no son necesarias.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: Transformers con PEFT (`PeftModel`), versión fusionada `PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria`, y GGUF mediante `transcribe.cpp`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER disártrica | CER típica | Licencia |
|---|---|---|---|---|---|
| PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA | 0,6B (46,5M entrenables) | Segmentos de 29,5 s | 0,79 % | 1,97 % | Apache 2.0 |
| Qwen/Qwen3-ASR-0.6B-hf (base) | 0,6B | Segmentos de 29,5 s | 4,26 % | 4,63 % | No disponible |
| LoRA solo disártrica (referencia del autor) | 0,6B | Segmentos de 29,5 s | 0,79 % | 8,02 % | Apache 2.0 |
| Ajuste completo solo disártrica (referencia del autor) | 0,6B | Segmentos de 29,5 s | 0,79 % | 15,01 % | Apache 2.0 |

## Limitaciones y advertencias

- Solo soporta coreano; no se ha validado en otros idiomas.
- El rendimiento se degrada notablemente en dominio externo: CER del 13,11 % y WER del 32,03 % en el conjunto de conferencias AI-Hub 71627, muy por encima de las cifras en dominio.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- El modelo está especializado en habla disártrica y típica de los corpus AI-Hub; puede no generalizar a otras condiciones patológicas o acentos.
- Los segmentos de audio deben ser de 16 kHz mono y no superar los 29,5 s, lo que requiere segmentación previa para audios largos.
- La salida incluye un prefijo de idioma que debe eliminarse; un manejo incorrecto puede introducir texto espurio en producción.
- Requiere versiones específicas de `transformers` (>= 5.13.0) y `peft` (>= 0.14.0), lo que puede complicar la integración en entornos con dependencias fijadas.
- Riesgo de alucinación en transcripciones: como todo modelo generativo, puede producir texto plausible no presente en el audio, especialmente con ruido o habla muy degradada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los corpus AI-Hub pueden tener condiciones propias que conviene revisar.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Modelo fusionado: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria
- Versión GGUF: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-GGUF
- Colección del proyecto: https://huggingface.co/collections/PL-HFT/korean-dysarthria-speech-recognition-asr-6b1a088111a2ac5d849700d7
- Tarjeta en coreano: https://huggingface.co/PL-HFT/Qwen3-ASR-0.6B-ko-dysarthria-LoRA/blob/main/README.ko.md
