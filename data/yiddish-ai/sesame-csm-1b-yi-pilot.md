# Yiddish-AI/sesame-csm-1b-yi-pilot

## Resumen
Yiddish-AI/sesame-csm-1b-yi-pilot es un ajuste fino completo (bf16) del modelo Sesame CSM-1B, desarrollado por Yiddish-AI, especializado en síntesis de habla en inglés o yiddish jasídico (Heimish Yiddish) para conversaciones de dos hablantes. Parte de la base de que sesame/csm-1b, una Lima de texto a habla con códec Mimi congelado, está pensando en la reproducción de diálogo y no solo en la síntesis de voz monocromática.

El modelo cobra relevancia porque ofrece capacidad de reproducción de diálogo de dos locutores en una variante minoritaria (yiddish avni, yi), con licencia Apache 2.0 que permite uso comercial. Se entrenó con 106,58 horas del dataset Yiddish-AI/yiddish-speech-unified-qa, con onboarding de las referencias de cada hablante y importancia de las pérdidas en el prefijo.

| Parámetro | Valor |
|---|---|
| Arquitectura | CSM de Sesame sobre códec Mimi (base sesame/csm-1b); no se detalla más en la información disponible |
| Parámetros totales | 1.648.942.945 (metadatos del Hub); 1,55B entrenables sin el códec; código Mimi congelado en fp32 |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible; pesos publicados en bf16 |
| Idiomas soportados | yi (inglés o yiddish jasídico, variante Heimish) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un ajuste fino completo (bf16) sobre sesame/csm-1b, del que se conservan los pesos no códec (1,55B de parámetros entrenables) y se congela el códec Mimi en fp32. No se proporciona más detalle sobre el número de capas, dimensiones ni mecanismo de atención en la información disponible.

El entrenamiento tiene 8500 pasos, con acumulación de gradiente 4, tasa de aprendizaje 4e-5, 5 % de calentamiento y decaimiento coseno; el mejor punto de control se encontró en el paso 1000. Se usó el dataset Yiddish-AI/yiddish-speech-unified-qa (v2/podcast_dialogue_scaled_20261225/, 106,58 h de estudio, 5 439 ventanas exactas de dos hablantes) con normalización fonética latina "nostress + notags" y deletreo automático de dígitos en yiddish. Cada ejemplo de entrenamiento y validación se condicionó a dos turnos de referencia no solapados del mismo episodio (S1 y S2), con la pérdida del prefijo enmascarada (-100). La pérdida de validación paso de 7,9317 (paso 0) a 7,1249 (mejor, paso 1000). El entrenamiento se hizo en 1× A100 80GB PCIe con un coste total de 6,7625 USD.

## Capacidades
- Síntesis de voz (TTS) con formato de diálogo entre dos hablantes ("dialogue-tts").
- Condicionamiento por audio de referencia: el modelo recibe turnos previos de S1 y S2 del mismo episodio para mantener consistencia de locutores.
- Reproducción de yiddish jasídico (Heimish Yiddish) con normalización fonética latina y deletreo automático de dígitos.
- Generación de audio en mp3 según la evaluación reportada.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada distinto del condicionamiento de referencia.
- No se documenta "modo thinking".

## Casos de uso
- Síntesis de audio para podcast: el modelo está entrenado con diálogos de podcast de dos hablantes; se usaría para convertir guiones en yiddish en audio con dos voces alternas.
- Producción de audiolibros y contenido educativo en yiddish jasídico: se podría generar narración de dos personajes manteniendo la coherencia de voces mediante los turnos de referencia.
- Accesibilidad para comunidades que usan yiddish: convertir textos en audio para personas con dificultades de lectura, usando la voz de referencia del episodio.
- Arqueología o museos con audio guía en yiddish: generar guías de voz para visitantes en esta variante lingüística.
- Localización de contenido multimedia: doblaje de diálogos cortos de dos locutores a yiddish para proyectos en los que no existe una plataforma TTS comercial en este idioma.
- Pruebas de concepto de agentes conversacionales con salida de voz en yiddish: el modelo puede servir de capa TTS en un pipeline de diálogo siempre que el texto se normalice según el formato "nostress + notags".
- Investigación en TTS para lenguas minoritarias: línea base reproducible con licencia Apache 2.0 y dataset público asociado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único indicador publicado es la evaluación interna: pérdida de validación 7,9317 → 7,1249 (mejor en el paso 1000) y "Eval Mean RTF" de 2,347× sobre 8 diálogos fijos multi-hablante y un episodio rodante acotado a 3 minutos.

| Métrica | Valor |
|---|---|
| Pérdida de validación (inicio) | 7,9317 |
| Pérdida de validación (mejor, paso 1000) | 7,1249 |
| Eval Mean RTF | 2,347× |
| Pasos de entrenamiento | 8500 |

No hay comparación pública con otros modelos de la categoría en la información disponible.

## Requisitos de hardware
- Inferencia: no hay datos oficiales de VRAM; con 1,65B parámetros en bf16, la estimación orientativa es de aproximadamente 4–6 GB de VRAM para pesos más estado intermedio, aunque no se confirma en la información disponible.
- GPU de entrenamiento reportada: 1× NVIDIA A100 80GB PCIe.
- GPU recomendadas para inferencia: no se documentan; por tamaño, cabría en tarjetas consumer de gama media-alta tipo RTX 4090 (24 GB) o incluso 16 GB, aunque la VRAM exacta no está confirmada.
- Opciones de despliegue: no se documentan servidores soportados (vLLM, llama.cpp, Ollama, TGI, etc.); los pesos son safetensors y el códec Mimi se conserva en fp32.
- Latencia y throughput: el único dato es el "Eval Mean RTF" de 2,347×, sin contexto de hardware en la información disponible.
- El modelo no está pensado para ejecutarse en CPU en producción, aunque no se descarta en la información disponible.

## Comparativa con modelos similares
No se dispone de comparativas con otros modelos de TTS en yiddish o dialectos jasídicos en la información proporcionada. La referencia directa es el modelo base:

| Modelo | Parámetros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yiddish-AI/sesame-csm-1b-yi-pilot | 1.648.942.945 (1,55B entrenables sin códec) | no disponible | no disponible (solo RTF y pérdida de validación) | apache-2.0 | Hugging Face |
| sesame/csm-1b (base) | no disponible (modelo base) | no disponible | no disponible | no disponible en la información | Hugging Face |

## Limitaciones y advertencias
- Sesgos: el modelo se entrenó con 106,58 horas de una única variedad (Heimish Yiddish) y diálogos de podcast; puede no representar otras variedades de yiddish ni otros estilos de habla.
- Alucinación: no se han publicado evaluaciones de fidelidad textual o de errores de pronunciación; la pérdida de validación y el RTF no garantizan precisión fonética en producción.
- Idiomas: solo se declara yi; no hay evidencia de generalización a otros idiomas o a variantes no jasídicas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y sus términos no se detallan en la información disponible.
- Ventana de contexto: no disponible, por lo que no se puede garantizar el manejo de turnos largos.
- Calidad limitada: el mejor punto de control se encontró en el paso 1000 de 8500, lo que sugiere que el entrenamiento no siguió mejorando; el RTF de 2,347× indica síntesis más lenta que tiempo real y puede ser insuficiente para aplicaciones de baja latencia.
- Egreso de datos: el modelo es un "pilot" con 0 descargas y 0 likes en el Hub, sin garantías de madurez.

## Enlaces
- Hugging Face: https://huggingface.co/Yiddish-AI/sesame-csm-1b-yi-pilot
- Modelo base: https://huggingface.co/sesame/csm-1b
- Dataset citado: https://huggingface.co/datasets/Yiddish-AI/yiddish-speech-unified-qa
- No se han encontrado otros enlaces (paper, blog, demo) en la información disponible.
