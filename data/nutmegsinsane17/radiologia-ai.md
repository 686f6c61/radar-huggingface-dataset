# Nutmegsinsane17/radiologia-ai

## Resumen

Radiologia AI 0.9 es un modelo de lenguaje especializado en radiología desarrollado por Tekhnologia, construido como un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 (Alibaba Cloud, licencia Apache-2.0). Su propósito es funcionar como asistente on-device dentro de la aplicación Radiologia: convierte dictado clínico en informes estructurados, redacta versiones para pacientes, realiza una segunda lectura de informes frente al dictado original y actúa como herramienta docente para profesionales en formación.

El modelo se distribuye en formato GGUF cuantizado a 4 bits (Q4_K_M), con un tamaño de repositorio de 2,5 GB, lo que permite ejecución local en hardware de consumo. Cuenta con 4.022.468.096 parámetros en los pesos completos del modelo base. La ficha del modelo lo posiciona explícitamente como una ayuda de redacción y enseñanza para clínicos cualificados, no como dispositivo médico, y exige revisión y firma del radiólogo responsable de cada informe.

Su relevancia radica en la especialización vertical: parte de un modelo generalista de 4B parámetros y lo orienta a un flujo de trabajo clínico concreto (dictado, informe estructurado, segunda lectura, versión para paciente) manteniendo un despliegue ligero y local, lo que resulta relevante para entornos sanitarios con requisitos de privacidad de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (pesos completos del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF 4-bit (Q4_K_M); cuantizacion con imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (con licencia adicional LICENSE-RADIOLOGIA-AI.txt para nombre, curriculo, instrucciones y fine-tuning) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 2,5 GB |
| SHA-256 | 3605803b982cb64aead44f6c1b2ae36e3acdb41d8e46c8a94c6533bc4c67e597 |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Descargas / likes | 3 / 0 |
| Fecha de creacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-4B-Instruct-2507, un modelo denso de aproximadamente 4.000 millones de parámetros de la familia Qwen3 de Alibaba Cloud. Sobre esos pesos base se ha aplicado un ajuste fino orientado a tareas radiológicas, según indica la model card: curriculo, instrucciones y fine-tuning propios de Tekhnologia. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La distribución se realiza exclusivamente en GGUF 4-bit (Q4_K_M) con cuantización imatrix, lo que reduce el peso a 2,5 GB y facilita la inferencia local. La model card indica que se trata de una preview con los pesos base ejecutados con las instrucciones propias de Radiologia. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés orientada a dominio clínico y radiológico.
- Conversión de dictado en informes radiológicos estructurados.
- Redacción de versiones del informe dirigidas a pacientes.
- Segunda lectura: contraste de un informe existente frente al dictado original.
- Funcionalidad docente para formación de clínicos.
- Modo conversacional (etiqueta `conversational` en los tags del Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Dictado a informe estructurado: el modelo recibe la transcripción del dictado del radiólogo y genera un informe con secciones estructuradas, reduciendo el tiempo de redacción manual en el flujo de la aplicación Radiologia.
- Segunda lectura automática: se compara el informe final con el dictado original para detectar omisiones o discrepancias antes de la firma del radiólogo, funcionando como control de calidad documental.
- Comunicación con pacientes: generación de una versión en lenguaje llano del informe técnico, adaptada a pacientes sin formación médica, a partir del mismo dictado.
- Formación de residentes: el modelo actúa como tutor explicando hallazgos y estructura de informes en sesiones de estudio, aprovechando su ajuste con curriculo docente.
- Despliegue on-device en entornos sanitarios: al ejecutarse en GGUF 4-bit de 2,5 GB, puede correr localmente en equipos del hospital sin enviar datos clínicos a la nube, lo que encaja con requisitos de privacidad.
- Asistencia en estaciones de trabajo con GPU de consumo: integrable mediante llama.cpp u Ollama en portátiles o estaciones con GPU modestas para redacción asistida en tiempo real.
- Prototipado de pipelines clínicos: al ser compatible con endpoints y formato GGUF, sirve para probar integraciones de dictado-informe en entornos de desarrollo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB en cuantización Q4_K_M (tamaño del archivo de 2,5 GB más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. En GPUs de datacenter (A100, H100) funcionaría pero estaría infrautilizada.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer con 4 GB o más de VRAM, y también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Especializacion |
|---|---|---|---|---|---|
| Radiologia AI 0.9 | ~4B | No disponible | GGUF Q4_K_M | Apache-2.0 (+ licencia adicional) | Radiologia / informes clinicos |
| Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible | Safetensors / GGUF | Apache-2.0 | Generalista, multilingue |
| Modelos medicos open source de ~4B | No disponible | No disponible | Variable | Variable | Dominio medico general |

La comparativa más directa es con su modelo base Qwen3-4B-Instruct-2507: mismo tamaño y licencia Apache-2.0, pero el base es generalista y multilingüe, mientras que Radiologia AI está ajustado al inglés y al dominio radiológico con instrucciones y curriculo propios. No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo frente a alternativas médicas de tamaño similar.

## Limitaciones y advertencias

- No es un dispositivo médico: la model card lo declara explícitamente como ayuda de redacción y enseñanza para clínicos cualificados; todo informe debe ser revisado y firmado por el radiólogo responsable.
- Riesgo de alucinación en contenido clínico: al ser un modelo de 4B parámetros ajustado, puede generar hallazgos o estructuras plausibles pero incorrectas; la segunda lectura y revisión humana son obligatorias.
- Idioma: solo inglés; no se documenta soporte de español ni otros idiomas, lo que limita su uso directo en entornos clínicos hispanohablantes.
- Longitud de contexto no documentada: no se especifica la ventana de contexto, lo que dificulta planificar casos con dictados o informes extensos.
- Licencia: Apache-2.0 para los pesos, pero con LICENSE-RADIOLOGIA-AI.txt que restringe el uso del nombre, curriculo, instrucciones y fine-tuning de Tekhnologia; revisar antes de uso comercial o redistribución.
- Estado preview: la model card lo describe como preview con pesos base e instrucciones propias, por lo que la calidad del ajuste puede no estar consolidada.
- Adopción mínima: 3 descargas y 0 likes en el Hub, sin evidencia comunitaria de validación clínica ni benchmarks publicados.
- Cuantización única Q4_K_M: no se ofrecen variantes de mayor precisión (Q8, FP16) en el repositorio, lo que limita la evaluación de impacto de la cuantización en precisión clínica.

## Enlaces

- Hugging Face: https://huggingface.co/Nutmegsinsane17/radiologia-ai
- Aplicación Radiologia (Tekhnologia): https://radiologia.in
- Modelo base Qwen/Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
