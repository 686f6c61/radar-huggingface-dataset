# Yemen-JPT/SafeGuard

## Resumen

SafeGuard es un modelo de generacion de texto ajustado para asistencia en seguridad digital dirigida a periodistas, desarrollado por Yemen-JPT en colaboracion con RaidanPro y Press House. Se presenta como un derivado del modelo base tomvaillant/gemma4-e4b-journalist, sobre el que se aplica un ajuste LoRA orientado a consultas de proteccion y seguridad digital en contexto periodistico, con soporte declarado para arabe e ingles.

El modelo se distribuye en formato GGUF y safetensors, con una arquitectura declarada gemma4, 7.52B parametros y una ventana de contexto de 131.072 tokens. Su relevancia radica en cubrir un nicho poco atendido: orientacion practica en seguridad digital (proteccion de fuentes, comunicaciones seguras, verificacion de informacion) para profesionales de medios, especialmente en entornos araboparlantes.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; el autor no aporta resultados de benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (familia declarada; detalles internos no disponibles) |
| Parametros totales | 7.52B (según metadatos del artefacto) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | no disponible (se publica GGUF, sin listar variantes concretas) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La model card declara la arquitectura gemma4 con 7.52B parametros y un contexto de 131.072 tokens. El modelo es un ajuste LoRA del modelo base tomvaillant/gemma4-e4b-journalist, segun los metadatos de Hugging Face (base_model y base_model:quantized). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

Tampoco se detallan innovaciones tecnicas concretas (mecanismos de atencion, decodificacion especulativa, etc.). La unica informacion sobre el proceso de ajuste es que se trata de un LoRA orientado a consultas de seguridad digital en contexto periodistico. El tamano del repositorio es de 6.5 GB.

## Capacidades

- Generacion de texto conversacional en arabe e ingles.
- Asistencia en seguridad digital para periodistas: proteccion de fuentes, higiene de comunicaciones y orientacion en riesgos digitales (uso previsto declarado, no medido).
- Apoyo a tareas de verificacion y contexto periodistico, segun la descripcion del proyecto YemenJPT.
- Ventana de contexto amplia (131.072 tokens) apta para documentos largos y conversaciones multi-turno extensas.
- Pipeline declarado text-generation con libreria transformers.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento. Los tags incluyen image-text-to-text, pero la model card no describe capacidades multimodales; debe tratarse como no verificado.

## Casos de uso

- Asistencia a periodistas en proteccion de fuentes: el modelo puede responder consultas sobre practicas de comunicacion segura y gestion de riesgos digitales, con 131.072 tokens de contexto para incorporar protocolos internos de la redaccion.
- Redaccion y traduccion bilingue arabe-ingles: generacion de borradores y traduccion de material editorial entre ambos idiomas declarados.
- Verificacion y contextualizacion de informacion: apoyo en la revision de afirmaciones y organizacion de evidencia en flujos de fact-checking, con validacion humana obligatoria.
- Formacion interna en seguridad digital: generacion de materiales de capacitacion y respuestas a preguntas frecuentes del personal de medios.
- Chatbot de soporte para organizaciones periodisticas: atencion de consultas internas sobre procedimientos de seguridad, desplegable via Ollama o llama.cpp gracias al formato GGUF.
- Analisis de documentos extensos: resumen y extraccion de puntos clave en informes o expedientes largos aprovechando la ventana de 131.072 tokens.
- Investigacion OSINT asistida: apoyo en la estructura de consultas y organizacion de hallazgos, segun el enfoque declarado del proyecto YemenJPT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card advierte que las descripciones representan usos previstos y no rendimiento medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 7.52B parametros: en cuantizacion de 4 bits cabe en torno a 5-6 GB de VRAM; en fp16 requeriria aproximadamente 15-16 GB. Estas cifras son estimaciones genericas, no datos del autor.
- GPU recomendadas: no especificadas. Para fp16, GPUs de 16 GB o mas (RTX 4090, A100, H100); para cuantizaciones bajas, GPUs consumer de 8 GB o mas.
- Cabe en GPU consumer: previsiblemente si, en cuantizaciones GGUF de 4 bits, aunque no hay confirmacion del autor.
- Opciones de despliegue: transformers, llama.cpp y Ollama (existe una release relacionada en Ollama: YemenJPT/OSINT-SafeGuard). vLLM y TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo base declarado es tomvaillant/gemma4-e4b-journalist, con el que comparte arquitectura y contexto; SafeGuard anade un ajuste LoRA especifico de seguridad digital periodistica.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SafeGuard (Yemen-JPT) | 7.52B | 131.072 | Apache-2.0 | Ajuste LoRA de gemma4-e4b-journalist; arabe/ingles |
| tomvaillant/gemma4-e4b-journalist | no disponible | no disponible | no disponible | Modelo base declarado |
| Otras alternativas | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente que las capacidades descritas son usos previstos y no rendimiento medido; no hay benchmarks.
- Riesgo de alucinacion: al ser un modelo generativo de 7.52B sin datos de evaluacion, los hechos y fuentes deben validarse de forma independiente y preservar el juicio editorial humano.
- Sesgos conocidos: no documentados; el entrenamiento se centra en contexto yemeni y araboparlante, lo que puede limitar la generalizacion a otros contextos.
- Idiomas: solo arabe e ingles declarados; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base tomvaillant/gemma4-e4b-journalist, cuya licencia no se detalla en la informacion disponible.
- La etiqueta image-text-to-text aparece en los tags, pero la model card no describe capacidades multimodales; no asumir vision sin verificacion.
- El recuento de parametros (7.52B) proviene de metadatos sin verificar segun Hugging Face; no debe usarse para inferir tamano de pesos ni VRAM con precision.
- No se documentan mecanismos de seguridad adicionales (filtros, moderacion) pese al nombre SafeGuard.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yemen-JPT/SafeGuard
- Archivos del repositorio: https://huggingface.co/Yemen-JPT/SafeGuard/tree/main
- Modelo base: https://huggingface.co/tomvaillant/gemma4-e4b-journalist
- Catalogo de modelos YemenJPT: https://huggingface.co/Yemen-JPT/models
- Datasets YemenJPT: https://huggingface.co/Yemen-JPT/datasets
- Release en Ollama: https://ollama.com/YemenJPT/OSINT-SafeGuard
- Repositorio GitHub: https://github.com/YemenJPT
- AI Skills: https://github.com/YemenJPT/YemenJPT-AI-Skills
- Web del proyecto: http://yemenjpt.raidan.pro
- Press House: https://ph-ye.org
- RaidanPro: https://raidan.pro
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
