# quynhphuong1209/Rehab-Qwen3.5-2B-GGUF

## Resumen

Rehab-Qwen3.5-2B-GGUF es un ajuste fino en formato GGUF del modelo Qwen/Qwen3.5-2B, desarrollado por el usuario quynhphuong1209 para el sistema Rehab AI Monitor (rehab-ai-monitor.com). Está orientado a asistencia conversacional bilingüe (vietnamita e inglés) en el ámbito de la rehabilitación fisioterapéutica, combinada con conversación general, y se distribuye como un único archivo cuantizado Q4_K_M de 1,32 GB.

El modelo parte de Qwen3.5-2B (~2,22 mil millones de parámetros) y se ha entrenado en dos fases: ajuste supervisado con QLoRA de 4 bits y posterior optimización con DPO sobre pares de preferencia. El resultado es un asistente ligero pensado para ejecutarse en local mediante llama.cpp o LM Studio, con recomendaciones explícitas de seguridad clínica ante señales de alarma en ejercicios de rehabilitación.

Su relevancia actual radica en su perfil de despliegue: un modelo pequeño, con licencia Apache 2.0, que cabe en GPUs de consumo y se integra en un flujo de cinco modelos del proyecto Rehab AI Monitor (tres modelos conversacionales de 2B, 4B y 9B, más dos modelos de visión de movimiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 2.224.153.408 (~2,22 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (único archivo publicado) |
| Idiomas soportados | Vietnamita (vi) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-2B, un transformer de aproximadamente 2,22 mil millones de parámetros. El ajuste se realizó en dos etapas documentadas por el autor: primero, un SFT con QLoRA de 4 bits (rango r=16, lora_alpha=32, 2 épocas, learning rate 1,2e-4) sobre una GPU Tesla T4 con respaldo en float32; después, una etapa de DPO (beta=0,1, learning rate 2e-5). Los parámetros entrenables ascendieron a 10.911.744, un 0,4906 % del total.

El conjunto de datos de SFT combinó 1.916 filas propias del proyecto (478 en vietnamita y 478 en inglés de contenido de rehabilitación fisioterapéutica, más 960 de conversación abierta y multi-turno) con 1.442 ejemplos de replay en vietnamita procedentes de vi-alpaca, sumando 3.358 ejemplos de entrenamiento y 96 de validación. La etapa DPO utilizó 270 pares de preferencia derivados de 45 pares únicos, orientados a corregir rechazos mecánicos en preguntas generales de salud, mejorar la naturalidad del vietnamita y penalizar formulaciones robóticas. El entrenamiento SFT constó de 420 pasos (27 min 54 s) con pérdida final de entrenamiento de 0,6282 y mejor pérdida de evaluación de 0,5171; el DPO constó de 34 pasos (3 min 26 s), alcanzando en el paso 30 una precisión de 1,0000 y un margen de 8,4926.

No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá del propio pipeline de ajuste.

## Capacidades

- Generación de texto conversacional en vietnamita e inglés, con respuestas directas en vietnamita natural.
- Asistencia especializada en rehabilitación fisioterapéutica (PHCN), incluyendo consejos de seguridad ante señales de alarma (por ejemplo, dolor agudo o situaciones peligrosas durante ejercicios).
- Educación sanitaria general sin rechazos mecánicos predefinidos.
- Conversación multi-turno y chat abierto.
- Razonamiento básico y aritmética elemental (el autor cita como verificado "48 / 6 = 8" y que el hielo flota).
- Capacidad multilingüe limitada a vietnamita e inglés.
- Etiquetas think disponibles en el modelo base, pero el autor recomienda desactivar el modo de razonamiento en LM Studio para evitar latencia oculta.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Chat de asistencia en rehabilitación para pacientes: el modelo responde en vietnamita natural a dudas sobre ejercicios de fisioterapia y emite avisos de seguridad cuando detecta síntomas de alarma, integrándose en la ruta de chat del sistema Rehab AI Monitor.
- Educación sanitaria general: al haberse corregido mediante DPO el rechazo mecánico ante preguntas de salud no estrictamente de rehabilitación, puede atender consultas cotidianas de bienestar con respuestas útiles.
- Despliegue local en clínica o consulta: con un único archivo GGUF Q4_K_M de 1,32 GB y ajustes recomendados (temperatura 0,4, repeat penalty 1,1), puede ejecutarse en equipos con GPU de consumo sin conexión a servicios en la nube.
- Modo rápido o de baja latencia dentro de un enrutado multi-modelo: el autor lo posiciona como opción "2B Nhanh / 2B Fast" frente a los modelos 4B y 9B del mismo proyecto para consultas simples.
- Generación de mensajes cotidianos en vietnamita: el ajuste DPO mejora la naturalidad en textos como felicitaciones de cumpleaños (el autor cita el uso de "tuoi moi" en lugar de repetir "nam moi").
- Investigación y docencia sobre ajuste fino eficiente: el repositorio documenta de forma reproducible el pipeline QLoRA + DPO sobre una T4, útil como referencia educativa de fine-tuning de bajo coste.
- Evaluación de seguridad clínica en prototipos: puede servir como primer filtro conversacional antes de la pasarela de seguridad clínica del sistema, siempre con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de entrenamiento (pérdidas de SFT y DPO) y comprobaciones cualitativas descritas en la sección de límites conocidos.

## Requisitos de hardware

- VRAM estimada para inferencia: coherente con un archivo GGUF Q4_K_M de 1.322.981.728 bytes (~1,32 GB), más la sobrecarga de contexto y de la propia librería llama.cpp; el autor no publica cifras exactas de VRAM.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4; para inferencia no se especifican GPU concretas.
- GPU de consumo: por el tamaño del archivo cuantizado, es apto para GPUs de consumo con al menos unos pocos GB de VRAM libres, aunque no se documentan modelos concretos probados.
- Opciones de despliegue: llama.cpp (librería declarada) y LM Studio (con ajustes recomendados por el autor); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que activar el modo de razonamiento (etiquetas think) añade latencia oculta y recomienda desactivarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Rehab-Qwen3.5-2B-GGUF (este) | ~2,22 B | No disponible | Apache-2.0 | GGUF Q4_K_M en Hugging Face | Ajustado para rehabilitación bilingüe vi/en |
| Rehab-Qwen3.5-4B-GGUF | No disponible | No disponible | No disponible | Publicado por el mismo autor | Recomendado por el autor para razonamiento y geografía más sólidos |
| Rehab-Qwen3.5-9B-GGUF | No disponible | No disponible | No disponible | Publicado por el mismo autor | Variante "Deep" del mismo sistema |
| Qwen/Qwen3.5-2B (base) | ~2,22 B | No disponible | No disponible en la información | Hugging Face | Modelo base sin ajuste especializado en rehabilitación |

## Limitaciones y advertencias

- Ámbito clínico restringido: el propio autor indica que es un asistente de investigación y educación, no apto para diagnóstico médico ni para prescribir tratamientos.
- Capacidad limitada por el tamaño (2B): el autor reconoce errores en geografía local de Vietnam (mezcla provincias cercanas, por ejemplo en referencias a Da Nang) y en aritmética con unidades mixtas (cita "3 m - 80 cm" respondido como "20 cm" en lugar de "220 cm").
- Riesgo de alucinación inherente a modelos de este tamaño; se recomienda usar 4B o 9B cuando se requiera mayor fiabilidad.
- Soporte idiomático limitado a vietnamita e inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no especificada, lo que dificulta planificar conversaciones largas o RAG con documentos extensos.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre el uso clínico recae en el integrador; el modelo no sustituye la revisión de un profesional sanitario.
- Modo de razonamiento: activar las etiquetas think puede introducir latencia oculta; el autor recomienda desactivarlo.
- Metadatos: el recuento de parámetros del repositorio está marcado como no verificado en la información de Hugging Face; los datos de parámetros provienen de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/Rehab-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Proyecto Rehab AI Monitor: https://rehab-ai-monitor.com
- Documentación del pipeline (referenciada en la model card): MODEL_PIPELINE_FLOW.md, dentro del repositorio del modelo
- Archivo de pesos: rehab-qwen3.5-2b-q4_k_m.gguf (SHA-256: 6b3f3cf1954a92c2d6a1b8189e130ffdb1eec79968ca7ddc51685edc03be1700)
