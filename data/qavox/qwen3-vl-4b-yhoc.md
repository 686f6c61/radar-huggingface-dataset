# qavox/qwen3-vl-4b-yhoc

## Resumen
qwen3-vl-4b-yhoc (v1.1.0) es un modelo multimodal texto+imagen derivado de `unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit` mediante QLoRA de 4 bits con la libreria Unsloth. Lo desarrolla el usuario `qavox` y esta especializado en asistencia sobre plantas medicinales y medicina tradicional vietnamita, con todas las referencias en vietnamita (idioma declarado: `vi`).

El modelo parte de la familia Qwen3-VL de 4.000 millones de parametros, una arquitectura vision-lenguaje que acepta imagenes y texto para responder preguntas sobre identificacion y propiedades de hierbas medicinales. El ajuste se realizo con LoRA (r=16, alpha=16) durante 3 epocas y un learning rate de 1.5e-4 sobre un conjunto de 1.069 ejemplos de entrenamiento, 151 de validacion y 120 de test, alcanzando una perdida de entrenamiento de 0.5217.

Es relevante para desarrolladores interesados en modelos pequenos (4B) ejecutables en local, con pesos publicados en formato GGUF q4_k_m y un Modelfile para Ollama, lo que permite inferencia multimodal offline en equipos de consumo. El repositorio ocupa 3,7 GB y se publica bajo el tag `herbal-medicine` con vista previa de chat conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje multimodal (texto + imagen) basada en Qwen3-VL; adaptador LoRA sobre la base, no arquitectura propia |
| Parametros totales | No especificado en la informacion disponible; el modelo base se identifica como 4B (Qwen3-VL-4B-Instruct) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF q4_k_m; base y adaptador entrenados con QLoRA 4-bit |
| Idiomas soportados | Vietnamita (`vi`) declarado; el base es multilingue pero no se documentan otros idiomas en el modelo ajustado |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (con `mmproj` para la parte de vision) |
| Tamano del repositorio | 3,7 GB |
| Version | v1.1.0 (tag git `v1.1.0`, publicada el 2026-12-28) |
| LoRA r / alpha | 16 / 16 |
| Epocas / LR | 3 / 0.00015 |
| Datos train / val / test | 1.069 / 151 / 120 |
| Train loss | 0.5217 |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura vision-lenguaje de Qwen3-VL (rama 4B Instruc), en la que un codificador visual procesa las imagenes y un transformer de lenguaje genera la respuesta condicionada al texto y a las imagenes. Sobre ese modelo base se aplico un ajuste fino supervisado mediante Unsloth QLoRA de 4 bits con rango 16 y alpha 16, 3 epocas y tasa de aprendizaje 1.5e-4. No se documenta uso de RLHF, DPO u otras tecnicas de alineacion posteriores en la informacion disponible.

Los datos de entrenamiento son un corpus especifico de 1.069 ejemplos (151 de validacion y 120 de test) orientado a consultas de hierbas medicinales y medicina tradicional vietnamita; no se detalla la composicion del dataset, el numero de tokens ni la distribucion texto/imagen. La version v1.1.0 se describe como una limpieza de formulaciones (eliminacion de frases de video/CTA/vlog) junto con la exportacion completa de GGUF y `mmproj`, lo que indica que se retiraron artefactos de las transcripciones usadas como fuente. El repositorio guarda el adaptador LoRA y el GGUF resultante, no la base completa en safetensors.

## Capacidades
- Generacion de texto en vietnamita focalizada en plantas medicinales y medicina tradicional.
- Capacidad multimodal texto+imagen: el base Qwen3-VL procesa imagenes, y el repositorio incluye `mmproj` para el componente visual en GGUF; el uso tipico es preguntar por una planta a partir de una foto.
- Conversacion multi-turno (tag `conversational`).
- Admitido mediante Ollama con el Modelfile incluido para ejecucion offline.
- Compatible con `endpoints_compatible` segun los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, codigo, matematicas, thinking mode ni audio en la informacion disponible; el base Qwen3-VL puede tenerlas, pero el ajuste no las garantiza ni las anuncia el autor.

## Casos de uso
- Identificacion asistida de plantas medicinales: el usuario envia una foto y pregunta por la especie y usos tradicionales; el modelo procesa la imagen con la rama visual y responde en vietnamita.
- Consultas educativas sobre medicina tradicional: preguntas de un estudiante o profesional sobre propiedades, partes usadas y preparaciones de hierbas, con una ventana conversacional y un modelo de 4B ejecutable en local.
- Despliegue offline en equipos modestos: uso del GGUF q4_k_m con Ollama en portatiles o estaciones sin GPU de gama alta, para consultas de campo sin conexion.
- Aplicaciones moviles o de escritorio con privacidad: inferencia local de un asistente de hierbas medicinales sin envio de imagenes a servicios en la nube.
- Prototipos de investigacion en etnobotanica: asistencia para etiquetar imagenes o generar descripciones iniciales en vietnamita, sujetas a revision humana.
- Base para ajustes adicionales: el adaptador LoRA puede combinarse o extenderse con nuevos ejemplos del mismo dominio sin reentrenar el modelo completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la perdida de entrenamiento (0,5217) y los recuentos de train, validacion y test (1.069/151/120); no hay metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- El modelo base es Qwen3-VL-4B, lo que corresponde aproximadamente a 8-9 GB en fp16/bf16 y en torno a 2,5-3 GB en GGUF q4_k_m; el repo pesa 3,7 GB incluyendo adaptador y GGUF.
- El GGUF q4_k_m con `mmproj` cabe en GPU de consumo con 6-8 GB de VRAM (RTX 3060, RTX 4060 Ti, RTX 4070 y superiores); las imagenes anaden memoria para la parte visual.
- Para servidores, opciones como A100, H100, L40S o RTX 4090 sobran para inferencia; no se han documentado velocidades ni latencia.
- Despliegue: Ollama con el Modelfile incluido (comando documentado en la model card), llama.cpp/GGUF con soporte multimodal y, para el adaptador LoRA, frameworks como vLLM o transformers con el modelo base; no se documenta TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qavox/qwen3-vl-4b-yhoc | base 4B (Qwen3-VL) + LoRA | Texto + imagen | Vietnamita | No disponible | Hugging Face, GGUF/Ollama |
| unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit (base) | 4B | Texto + imagen | Multilingue (no declarado en el ajuste) | La del base Qwen3-VL (no detallada aqui) | Hugging Face |
| Qwen3-VL-4B-Instruct (familia original) | 4B | Texto + imagen | Multilingue | Segun la politica de Qwen (consultar) | Hugging Face |
| Otros asistentes de hierbas medicinales en vietnamita | No disponible | No disponible | Vietnamita | No disponible | No disponible |

La comparativa con otros modelos de dominio especifico no esta disponible en la informacion proporcionada; el principal punto de referencia es el modelo base multilingue de Qwen3-VL.

## Limitaciones y advertencias
- El autor declara explicitamente que la informacion es solo de referencia basada en experiencia popular y no sustituye un diagnostico o una prescripcion medica; es un caso de uso de alto riesgo sanitario que exige revision profesional.
- Riesgo de alucinacion en identificacion de plantas, dosis o contraindicaciones; debe usarse solo como apoyo y con verificacion humana.
- Idioma: el ajuste esta orientado a vietnamita y no se documenta calidad en castellano ni en otros idiomas.
- Licencia no especificada en la informacion disponible; la restriccion comercial del modelo base y del adaptador debe verificarse antes de produccion.
- El conjunto de entrenamiento es pequeno (1.069 ejemplos), lo que limita la cobertura de especies, dialectos y formatos de imagen.
- El base es una cuantizacion de 4 bits (unsloth-bnb-4bit) y el GGUF es q4_k_m, por lo que hay perdida adicional respecto al modelo original en precision.
- No se documentan versiones de Qwen3-VL-4B-Instruct con herramientas o modo de razonamiento activadas, ni limites de contexto en la model card.
- Se recomienda fijar la revision `v1.1.0` al descargar, ya que el repositorio se actualizo en un intervalo corto (creado 2026-12-27, actualizado 2026-12-28).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/qavox/qwen3-vl-4b-yhoc
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct-unsloth-bnb-4bit
- Descarga via CLI: `huggingface-cli download qavox/qwen3-vl-4b-yhoc --revision v1.1.0 --include "gguf/*" --local-dir ./qwen3-vl-4b-yhoc_v1.1.0`
- Despliegue con Ollama: `ollama create yhoc-vl:v1.1.0 -f Modelfile` dentro de `./qwen3-vl-4b-yhoc_v1.1.0/gguf`
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
