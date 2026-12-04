# reaperdoesntknow/Qwen3.5-2B-CyberSec

## Resumen

Qwen3.5-2B-CyberSec es un ajuste fino (fine-tuning) del checkpoint Qwen3.5 2B de la familia Qwen, publicado por el usuario reaperdoesntknow y entrenado sobre el dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset. El modelo se distribuye en formato Transformers/Safetensors, con pesos de 2.274.069.824 parametros (aproximadamente 2,27 mil millones) y un tamano de repositorio de 4,6 GB. Su objetivo declarado es la experimentacion local y la investigacion sobre respuestas de modelos pequenos a instrucciones de ciberseguridad.

La relevancia de esta ficha reside en su caracter de ejemplo de ajuste fino especializado sobre una base reciente (Qwen3.5 2B) y de bajo coste computacional, lo que permite desplegarlo en hardware de consumo. No obstante, la propia model card advierte que no se publican resultados de benchmarks ni evaluaciones de seguridad, por lo que el modelo no debe considerarse una autoridad validada en ciberseguridad. Se trata, por tanto, de un artefacto de investigacion mas que de un producto listo para produccion.

La arquitectura declarada es Qwen3.5 conditional-generation con componentes de texto y vision (image-text-to-text), lo que lo situa como un modelo multimodal pequeno. El idioma soportado es unicamente ingles y la licencia es Apache-2.0, lo que facilita su uso comercial, aunque con las cautelas tecnicas que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 conditional-generation (transformer multimodal texto+vision) |
| Parametros totales | 2.274.069.824 (aprox. 2,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card principal; existe build GGUF en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers); variantes GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 en su variante de 2B parametros, identificada en la configuracion como "conditional-generation architecture with text and vision components". Esto implica que el checkpoint conserva la capacidad multimodal de la base (entrada image-text-to-text), aunque el ajuste fino se ha realizado sobre un dataset de instrucciones de ciberseguridad en texto. La carga se realiza mediante `AutoModelForMultimodalLM` y `AutoProcessor`, lo que confirma la presencia de un procesador multimodal.

El entrenamiento se asocia al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, un conjunto de instrucciones de ciberseguridad. La model card no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, tecnicas de RLHF/DPO ni criterios de seleccion de checkpoint. Tampoco se especifican innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El autor indica que el modelo se exporto en formato Transformers/Safetensors, presumiblemente tras un ajuste fino con Unsloth (tag `unsloth`).

## Capacidades

- Generacion de texto conversacional en ingles, orientada a instrucciones.
- Respuestas sobre conceptos y practicas de ciberseguridad (segun el dataset de ajuste).
- Capacidad multimodal heredada de la base Qwen3.5 2B: entrada de imagen y texto (image-text-to-text).
- Soporte de plantilla de chat mediante `apply_chat_template`.
- No se documenta soporte explicito de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun metadatos.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion sobre ajuste fino especializado: comparar las respuestas del checkpoint ajustado frente al modelo base unsloth/Qwen3.5-2B en prompts de ciberseguridad, para estudiar el efecto del dataset Trendyol.
- Prototipado local de asistentes de ciberseguridad: desplegar el modelo en una maquina de desarrollo para generar explicaciones preliminares sobre conceptos como privilegio minimo, segmentacion de red o gestion de parches, siempre con revision humana.
- Evaluacion cualitativa de respuestas: usar el modelo como generador de borradores para que un analista los revise y corrija, midiendo tasas de error y alucinacion.
- Experimentos de cuantizacion y conversion: emplear las variantes GGUF del repositorio hermano para probar el rendimiento en llama.cpp u Ollama en hardware de consumo.
- Generacion de material didactico de concienciacion: producir explicaciones en ingles sobre buenas practicas de seguridad para formacion interna, con validacion posterior por un experto.
- Pruebas de regresion de capacidades generales: verificar si el ajuste fino degrada habilidades generales del modelo base mediante un conjunto de prompts de control.
- Base para nuevos ajustes: utilizar este checkpoint como punto de partida para experimentos adicionales de instruction tuning en dominios relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe informe versionado de benchmarks, comparacion con baseline, resultado en test held-out ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 4,5-5 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,5-3 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): aproximadamente 1,5-2 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100/H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPU con 6-8 GB o mas; las variantes GGUF Q4 pueden ejecutarse incluso en equipos con 4 GB de VRAM.
- Opciones de despliegue: Transformers (segun la model card), llama.cpp/Ollama mediante el repositorio GGUF, y potencialmente vLLM o TGI si soportan la arquitectura Qwen3.5.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-2B-CyberSec | 2,27 B | no disponible | Apache-2.0 | Ajuste fino en ciberseguridad, sin benchmarks publicados |
| unsloth/Qwen3.5-2B (base) | 2 B (aprox.) | no disponible | no disponible en esta ficha | Modelo base sin ajuste especifico; referencia natural de comparacion |
| Otros ajustes de ciberseguridad de ~2B | variable | variable | variable | No se dispone de datos verificables en la informacion proporcionada |

La comparacion cuantitativa con alternativas no es posible con los datos disponibles, ya que no se publican metricas de rendimiento para este checkpoint.

## Limitaciones y advertencias

- El modelo puede generar orientacion tecnica incorrecta o insegura; no debe ejecutarse ningun comando generado sin revision y aislamiento.
- Riesgo de alucinacion: al no haber evaluacion publicada, se desconoce la tasa de respuestas erroneas en dominios de ciberseguridad.
- El dataset de entrenamiento puede contener errores, practicas obsoletas o material sensible de doble uso.
- No se documentan comprobaciones de contaminacion, preprocesado del dataset, hiperparametros ni criterios de seleccion de checkpoint.
- El modelo solo soporta ingles, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- No debe usarse como base unica para respuesta a incidentes, divulgacion de vulnerabilidades, control de acceso u otras decisiones de seguridad consecuentes.
- Aunque la licencia Apache-2.0 permite uso comercial, la ausencia de evaluaciones de seguridad desaconseja su despliegue en produccion sin validacion adicional.
- La longitud de contexto no esta documentada, lo que impide planificar conversaciones multi-turno largas con garantias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de ajuste: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Variantes GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
