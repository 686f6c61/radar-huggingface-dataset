# Rumiii/Qwen4-35B-A3B-CyberDefence

## Resumen

Qwen4-35B-A3B-CyberDefence es un ajuste fino (fine-tune) del modelo Qwen/Qwen4-35B-A3B, el primer modelo abierto de la serie Qwen4, desarrollado por el usuario Rumiii. Se trata de un asistente especializado en ciberseguridad defensiva (blue team) que responde preguntas y realiza análisis sobre inteligencia de amenazas, respuesta a incidentes, ingeniería de detección, seguridad en la nube, identidad y gobernanza. El modelo conserva la arquitectura de mezcla de expertos dispersa (MoE) del modelo base, con 35.000 millones de parámetros totales y solo 3.000 millones activos por token, además de una ventana de contexto nativa de 1.048.576 tokens y una pila multimodal heredada del base.

El ajuste se realizó mediante LoRA de atención en precisión de 16 bits (r=32), fusionado en BF16 de precisión completa, sobre el dataset Trendyol Cybersecurity Instruction-Tuning Dataset (47.271 filas de entrenamiento) más 144 ejemplos de identidad. El modelo está orientado a respuestas directas en modo "non-thinking" (sin traza de razonamiento larga) y se distribuye bajo licencia Apache 2.0, con pesos safetensors de aproximadamente 114 GB y cuantizaciones GGUF disponibles en un repositorio separado. Es relevante ahora porque ofrece una alternativa abierta y ejecutable localmente para equipos SOC que necesitan asistencia estructurada en marcos como MITRE ATT&CK, NIST CSF y Zero Trust sin depender de servicios propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa (Qwen4 MoE): 256 expertos, 8 enrutados + 1 compartido por token; atención híbrida de Gated DeltaNet (atención lineal) y Qwen Sparse Attention |
| Parametros totales | 35B (más 20B de embedding n-gram y 2B de MTP; 57B en total) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (nativa, heredada del modelo base) |
| Tipos de cuantizacion | GGUF: 10 cuantizaciones desde 25,0 GB (Q2_K) hasta 60,0 GB; Q4_K_M = 36,1 GB; pesos BF16 completos ~114 GB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, fusionado, sin adaptador); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE dispersa de Qwen4-35B-A3B: 256 expertos con 8 enrutados y 1 compartido por token, lo que da 35B parámetros totales y 3B activos por token. La capa de atención es híbrida, combinando Gated DeltaNet (atención lineal) con Qwen Sparse Attention. Además, el modelo base incluye 20B parámetros de embedding n-gram y 2B de MTP (multi-token prediction), lo que eleva el total a 57B. La ventana de contexto nativa es de 1.048.576 tokens.

El ajuste fino se realizó con LoRA de atención en 16 bits (r=32), fusionado posteriormente en BF16 de precisión completa, sin adaptador que cargar. Los datos de entrenamiento provienen del Trendyol Cybersecurity Instruction-Tuning Dataset (47.271 filas) más 144 ejemplos de identidad. El entrenamiento se orientó al modo "non-thinking" (sin traza de razonamiento larga) para respuestas directas. No se especifica en la información disponible si hubo RLHF o DPO, ni el número total de tokens de entrenamiento del modelo base.

## Capacidades

- Generación de texto y respuesta a preguntas en el dominio de ciberseguridad defensiva.
- Mapeo de amenazas a MITRE ATT&CK, NIST CSF, NIST SP 800, STIX/TAXII, Diamond Model, Zero Trust e ISO 27001.
- Respuesta a incidentes y forense digital (DFIR): triaje, contención, manejo de evidencias, playbooks, automatización SOAR.
- Ingeniería de detección y threat hunting: hipótesis de caza, reglas de detección, mapeo de técnicas.
- Inteligencia de amenazas (CTI) y análisis de indicadores.
- Seguridad en la nube y DevSecOps: forense multi-nube, seguridad de contenedores y Kubernetes, serverless, CNAPP.
- Seguridad de IA/ML: defensas ante ML adversarial, detección de envenenamiento de modelos, privacidad en aprendizaje federado.
- Identidad y gobernanza (mencionado en la descripción del modelo).
- Capacidad multimodal (imagen y vídeo de entrada) heredada del modelo base, aunque no formó parte de este ajuste fino.
- Identificación propia como Qwen4-35B-A3B-CyberDefence, con o sin system prompt.
- Rechazo entrenado de solicitudes de malware funcional o instrucciones de acceso no autorizado, ofreciendo alternativas defensivas.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Triaje de alertas en un SOC: el modelo puede recibir extractos de logs y alertas (gracias a la ventana de 1.048.576 tokens) y generar un análisis estructurado con mapeo a técnicas MITRE ATT&CK y pasos de contención recomendados, acelerando la clasificación inicial de incidentes.
- Respuesta a incidentes y DFIR: ante una descripción de un incidente, el modelo produce playbooks de contención, manejo de evidencias y coordinación con SOAR, usando el vocabulario de marcos NIST y procedimientos estándar que los equipos ya emplean.
- Ingeniería de detección: el modelo puede redactar reglas de detección y hipótesis de threat hunting a partir de descripciones de comportamiento sospechoso, mapeando a técnicas ATT&CK y controles NIST.
- Análisis de inteligencia de amenazas (CTI): procesar informes extensos y extraer indicadores, relacionarlos con el Diamond Model y STIX/TAXII, generando resúmenes accionables para el equipo de seguridad.
- Auditoría y cumplimiento de gobernanza: evaluar políticas y configuraciones frente a ISO 27001, NIST CSF y Zero Trust, generando recomendaciones de endurecimiento y listas de verificación.
- Seguridad en la nube y DevSecOps: revisar configuraciones de Kubernetes, contenedores o serverless y proponer medidas de endurecimiento (CNAPP) integrables en pipelines de CI/CD.
- Ejecución local en entornos sensibles: al disponer de cuantizaciones GGUF (Q4_K_M de 36,1 GB, Q2_K de 25,0 GB) y licencia Apache 2.0, puede desplegarse en infraestructura propia sin enviar datos confidenciales a servicios externos, algo crítico en seguridad corporativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 completos ocupan ~114 GB; las cuantizaciones GGUF van de 25,0 GB (Q2_K) a 60,0 GB, con Q4_K_M en 36,1 GB. La VRAM necesaria será al menos el tamaño de los pesos más el espacio para la caché KV, que crece con la longitud de contexto (hasta 1.048.576 tokens).
- GPU recomendadas: para BF16 completo se requiere un conjunto multi-GPU de alta gama (por ejemplo, varias A100/H100 de 80 GB). Para cuantizaciones GGUF, una GPU con 40-48 GB (A6000, A100 40 GB) puede ejecutar Q4_K_M; Q2_K podría caber en GPUs de 32 GB.
- Cabe en GPU de consumo: no de forma directa con las cuantizaciones más grandes; Q2_K (25,0 GB) podría ejecutarse en GPUs de consumo de 24 GB solo con offloading parcial a CPU, no confirmado en la información disponible.
- Opciones de despliegue: Transformers, vLLM, SGLang y llama.cpp (GGUF); también LM Studio y aplicaciones similares para GGUF.
- Latencia y throughput estimados: no disponibles. El modelo indica que con solo 3B parámetros activos por token la generación es eficiente una vez cargados los pesos, pero no se proporcionan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas. Como referencia estructural, el propio modelo base Qwen/Qwen4-35B-A3B comparte arquitectura, parámetros (35B totales, 3B activos), contexto (1.048.576 tokens) y licencia (Apache 2.0), diferenciándose únicamente por el ajuste fino en ciberseguridad defensiva. No se identifican en la información disponible otros modelos comparables de la misma categoría (asistentes de ciberseguridad defensiva basados en MoE de 35B).

## Limitaciones y advertencias

- Modelo de investigación y soporte a la decisión: puede cometer errores, incluidos identificadores de técnicas incorrectos, números de versión o referencias de controles; todo lo que se vaya a ejecutar debe verificarse contra fuentes autoritativas.
- Riesgo de alucinación en referencias técnicas (IDs de ATT&CK, controles NIST, versiones de software).
- Idioma: solo inglés; no se garantiza un rendimiento equivalente en castellano u otros idiomas.
- La capacidad multimodal (imagen/vídeo) proviene del modelo base y no formó parte del ajuste fino, por lo que su comportamiento en ese dominio no está validado para tareas de seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está entrenado para rechazar solicitudes de malware funcional o acceso no autorizado; no debe usarse para fines ofensivos.
- Modo recomendado "non-thinking": no se ha validado el comportamiento en modo thinking.
- Ventana de contexto de 1.048.576 tokens: el uso de contextos muy largos incrementa notablemente los requisitos de memoria (caché KV) y puede degradar la latencia.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso, lo que limita su integración directa en pipelines agénticos sin validación adicional.
- El recuento de parámetros figura como no verificado en la información de Hugging Face; el tamaño del repositorio (113,7 GB) corresponde a los pesos BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen4-35B-A3B-CyberDefence
- Cuantizaciones GGUF: https://huggingface.co/Rumiii/Qwen4-35B-A3B-CyberDefence-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
