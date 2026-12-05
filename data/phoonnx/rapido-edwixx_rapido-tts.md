# Phoonnx/rapido-edwixx_rapido-tts

## Resumen

Rapido-edwixx_rapido-tts es un modelo de síntesis de voz (text-to-speech) publicado por Phoonnx bajo el identificador `Phoonnx/rapido-edwixx_rapido-tts`. No se trata de un modelo entrenado desde cero por Phoonnx, sino de un empaquetado en formato ONNX del modelo original `edwixx/rapido-tts` (autor edwixx), adaptado para funcionar con la librería de inferencia phoonnx, que lo ejecuta tanto en Python como en el entorno OVOS. El modelo está orientado a la generación de voz en portugués de Brasil (`pt-BR`), según la configuración propia del modelo original.

El repositorio tiene un tamaño aproximado de 0,3 GB y declara licencia Apache 2.0, heredada del modelo upstream. La model card indica que el índice de voces de phoonnx no lista una voz asociada a este modelo, lo que limita su uso directo a través de esa interfaz. La información técnica disponible es escasa: no se detallan parámetros, arquitectura interna más allá de la etiqueta "Rapido", ni datos de entrenamiento.

La relevancia de esta ficha radica en documentar con rigor lo que el repositorio realmente ofrece y, sobre todo, lo que no ofrece, para que desarrolladores e investigadores puedan decidir con criterio si les sirve para un pipeline de TTS en portugués de Brasil o si deben acudir directamente al modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rapido (modelo de text-to-speech; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | fp32 (según la nota de licencia de la model card) |
| Idiomas soportados | pt-BR (portugués de Brasil) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,3 GB |
| Libreria de inferencia | phoonnx |
| Entradas | grafemas pt-BR (42 símbolos, según la model card) |
| Descargas en Hugging Face | 175 |
| Likes | 0 |

## Arquitectura y entrenamiento

La model card identifica la arquitectura únicamente con la etiqueta "Rapido" y enlaza a la colección de modelos Rapido empaquetados para phoonnx. No se proporcionan detalles sobre el tipo de red (si es un modelo acústico basado en transformer, un modelo de difusión, un vocoder neuronal o una combinación), ni sobre el número de parámetros, capas o dimensión de los embeddings. Tampoco se documenta el corpus de entrenamiento, el número de horas de audio, la composición del dataset ni si se aplicaron técnicas de alineamiento, RLHF o ajuste fino.

El único dato técnico concreto es que el modelo trabaja a nivel de grafemas para portugués de Brasil, con un alfabeto de 42 símbolos, y que los pesos se distribuyen en fp32 dentro de un contenedor ONNX. El empaquetado para phoonnx implica que la inferencia se realiza a través de esa librería, que actúa como capa de ejecución sobre ONNX Runtime. No hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o vocoders concretos.

## Capacidades

- Síntesis de voz a partir de texto en portugués de Brasil, operando sobre grafemas en lugar de fonemas.
- Generación de audio en formato ONNX ejecutable mediante la librería phoonnx.
- Integración con el ecosistema OVOS a través de phoonnx.
- Normalización de texto y conversión de script disponibles mediante el proyecto complementario scriptconv, aunque no se detalla si este modelo concreto los requiere.
- No se documentan capacidades de clonación de voz, control de emociones, multilocutor ni estilos.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).
- Capacidades multilingües: no, únicamente pt-BR según la configuración del modelo.
- No se documentan modos especiales como thinking, visión o audio de entrada.

## Casos de uso

- Lectura de artículos y contenido web en portugués de Brasil: el modelo convierte texto plano en voz, adecuado para aplicaciones de accesibilidad o lectura por voz en portugués brasileño, siempre que se integre a través de phoonnx.
- Asistentes de voz para el ecosistema OVOS: al estar empaquetado para phoonnx, encaja en pipelines de asistentes domésticos que ya usan OVOS y necesitan una voz en pt-BR.
- Generación de audiolibros o pódcasts automatizados: dado el tamaño reducido del repositorio (0,3 GB), puede desplegarse en servidores modestos para sintetizar lotes de texto en portugués.
- Pruebas de integración en pipelines de TTS: útil como modelo de referencia para validar la librería phoonnx y el flujo de grafemas a audio antes de adoptar modelos mayores.
- Prototipado de interfaces conversacionales en portugués de Brasil: permite generar respuestas habladas en demos y entornos de desarrollo sin depender de servicios en la nube.
- Investigación comparativa sobre TTS basado en grafemas: sirve para estudiar el rendimiento de un enfoque sin fonemizador explícito en pt-BR, aunque la falta de métricas publicadas limita el análisis cuantitativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,3 GB en fp32, por lo que la huella en memoria es previsiblemente baja, pero no se documenta el consumo real de ONNX Runtime.
- GPU recomendadas: no disponible. Al ser un modelo ONNX de pequeño tamaño, es probable que funcione en CPU, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño del repositorio podría caber en GPUs de consumo, pero no se aporta evidencia.
- Opciones de despliegue: phoonnx (Python y OVOS) sobre ONNX Runtime. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Contexto/parametros | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/rapido-edwixx_rapido-tts | TTS Rapido empaquetado | pt-BR | ONNX | Apache 2.0 | no disponible | Hugging Face, 175 descargas |
| edwixx/rapido-tts (upstream) | TTS Rapido original | pt-BR | no disponible | Apache 2.0 | no disponible | Hugging Face |
| Otros modelos de la colección Rapido de Phoonnx | TTS Rapido empaquetado | variable según modelo | ONNX | según modelo | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros de los modelos comparables para establecer una comparación cuantitativa. La alternativa más directa es el modelo upstream `edwixx/rapido-tts`, del que este repositorio es un empaquetado.

## Limitaciones y advertencias

- La información técnica es muy escasa: no hay parámetros, arquitectura detallada, datos de entrenamiento ni benchmarks publicados.
- El índice de voces de phoonnx no lista una voz para este modelo, lo que puede impedir su uso directo a través de esa interfaz y obligar a una integración manual.
- El modelo solo cubre portugués de Brasil; no se documentan otros idiomas.
- No se documentan sesgos, pero al carecer de información sobre el corpus de entrenamiento no es posible evaluar sesgos de género, acento o registro.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí existe riesgo de pronunciación incorrecta o artefactos de audio en palabras fuera del dominio de entrenamiento, sin datos para cuantificarlo.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream `edwixx/rapido-tts` y los términos de los datos de entrenamiento originales, no documentados aquí.
- No hay garantías de calidad en producción: sin métricas de MOS, inteligibilidad ni comparativas, su adopción en entornos reales requiere evaluación propia.
- El repositorio tiene 0 likes y 175 descargas, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoonnx/rapido-edwixx_rapido-tts
- Modelo upstream: https://huggingface.co/edwixx/rapido-tts
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv (normalización y fonemizadores): https://github.com/TigreGotico/scriptconv
- Colección Rapido para phoonnx: https://huggingface.co/collections/Phoonnx/rapido-6af8ecbfc1860f5bc2c6c670
