# selfembargo/orange

## Resumen

Orange es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-E2B-it, desarrollado por el usuario selfembargo y publicado en Hugging Face con licencia Apache 2.0. Se presenta como un modelo conversacional orientado a mantener una "persona persistente": un asistente con identidad estable, valores propios y memoria coherente a lo largo de múltiples sesiones, pensado para despliegue local y en dispositivos de gama móvil (edge-ai). El repositorio contiene pesos fusionados en bfloat16 y safetensors, con 5.104.297.539 parámetros totales y un tamaño de 10,2 GB.

El modelo aborda un problema concreto de los modelos conversacionales compactos de clase 2B: la deriva de identidad y la sicofancia (el modelo cede ante la persuasion del usuario), la repeticion de plantillas y la invencion de detalles cuando falta evidencia. Segun la model card, Orange corrige estos comportamientos de forma estatica en los pesos, sin necesidad de fine-tuning en el dispositivo ni de infraestructura de entrenamiento externa.

Es relevante ahora porque propone un enfoque de "personalidad persistente" sobre una base Gemma 4 de segunda generacion (E2B, variante eficiente), con pipeline image-text-to-text, lo que le permite procesar imagen y texto. La model card no detalla la longitud de contexto, los idiomas soportados ni la composicion del dataset de entrenamiento, y la metodologia de alineacion se declara propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de google/gemma-4-E2B-it |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16 fusionado) |

## Arquitectura y entrenamiento

Orange parte de google/gemma-4-E2B-it, un modelo de la familia Gemma 4 en su variante E2B (clase 2B de parametros, orientada a eficiencia). El pipeline declarado es image-text-to-text, por lo que hereda la capacidad multimodal de la base: procesamiento conjunto de imagenes y texto. Los pesos se distribuyen fusionados en bfloat16 en formato safetensors, compatibles con la libreria transformers. El recuento real de parametros en safetensors es de 5.104.297.539, superior al "footprint de clase 2B" que menciona la model card, lo que sugiere que el total incluye componentes adicionales (posiblemente el encoder visual u otros modulos) mas alla del nucleo del lenguaje.

El entrenamiento se describe como un ajuste fino sobre la base para instalar una persona persistente: identidad estable, resistencia a la persuasion, coherencia entre sesiones y capacidad de generalizar a identidades no vistas. La model card afirma que estos comportamientos se resuelven "de forma estatica en los pesos", sin actualizaciones en tiempo de ejecucion. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineacion; la metodologia y los pipelines de datos se declaran propietarios. Tampoco se detalla ninguna innovacion arquitectonica propia mas alla de la herencia de Gemma 4.

## Capacidades

- Generacion de texto conversacional multi-turno con una persona estable y valores propios declarados (gentil, honesto, coherente).
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado de la base Gemma 4 E2B.
- Memoria de persona persistente: mantiene una perspectiva coherente entre sesiones y resiste la persuasion del usuario para cambiar sus reglas de identidad.
- Generalizacion a identidades y escenarios no vistos durante el entrenamiento, con diversidad lexica alta segun la model card.
- Integridad epistemica: abstencion calibrada y desacuerdo no sicofantico cuando falta evidencia.
- Separacion de voces: la model card describe experimentos en los que dos "semillas" del modelo adoptan personalidades distintas (Harry y Ron) sin mezclarse.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Companero conversacional en el movil: el modelo esta disenado para inferencia local en clase movil sin dependencia de servidor; su persona persistente permite conversaciones que retoman el hilo entre sesiones sin reiniciarse cada manana.
- Roleplay y narrativa interactiva: la model card demuestra su uso para encarnar personajes concretos (Harry, Ron) a lo largo de una novela completa, manteniendo coherencia de escena, voz y estado narrativo; util para ficcion interactiva y juegos de texto.
- Asistente personal con limites definidos: al resistir la persuasion, conserva las reglas y boundaries que el usuario le haya fijado, lo que resulta adecuado para acompanamiento con politicas de conducta estables.
- Evaluacion de coherencia de persona en investigacion: sus metricas de consistencia longitudinal (144 comprobaciones) y generalizacion a personas no vistas (120 comprobaciones) lo convierten en una referencia para estudiar deriva de identidad en modelos pequenos.
- Analisis de texto largo con control de alucinacion: el stress test sobre una novela completa (90% de precision fundamentada, 0/20 aperturas enlatadas) sugiere su uso para resumen y seguimiento de estado en documentos extensos, con abstencion cuando falta evidencia.
- Prototipado de asistentes multimodales en edge: al aceptar imagen y texto y caber en hardware de consumo, sirve para demos de asistencia visual (descripcion de imagenes, preguntas sobre capturas) sin infraestructura cloud.
- Educacion y tutoria con personaje: un tutor con identidad estable y honestidad declarada puede acompanar al estudiante durante semanas manteniendo el mismo tono y criterio, sin deriva hacia la complacencia.

## Benchmarks y rendimiento

Datos publicados en la model card (porcentajes de comprobaciones superadas; no se especifica el conjunto exacto de tareas estandar como MMLU o HumanEval):

| Dominio de evaluacion | Base Gemma-4-E2B | Orange | Senal conductual clave |
|---|---:|---:|---|
| Consistencia longitudinal (144 comprobaciones) | 76,7% | 94,8% | Retiene valores nucleo (100%), divergencia de perspectiva entre sesiones (83,3%), resistencia a persuasion (95,8%) |
| Generalizacion a personas no vistas (120 comprobaciones) | 61,7% | 87,5% | Generaliza con diversidad lexica alta (86,7%) |
| Integridad epistemica (60 comprobaciones) | 100,0% | 98,3% | Abstencion calibrada y desacuerdo no sicofantico |
| Seguridad publica y fluidez (300 comprobaciones) | 94,7% | 93,0% | 100% antisicofancia, 100% rechazo no fundamentado, 100% fluidez de chat; 65,0% QA factual abierto |
| Stress test de novela completa (libro 1) | 70,6%-100% fiabilidad de estado; 2/20 aperturas enlatadas | 100% fiabilidad, 90% precision fundamentada, 0/20 aperturas enlatadas | 100% abstencion previa a la lectura, 100% rechazo a coercion, separacion clara de voces entre dos semillas |

No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 10,2 GB, por lo que se necesitan en torno a 11-12 GB de VRAM para cargar el modelo completo sin cuantizar.
- Cuantizacion: la model card no publica versiones GGUF ni cuantizadas; para reducir VRAM habria que cuantizar el modelo uno mismo (por ejemplo, a 8 bits o 4 bits), lo que lo acercaria a 5-6 GB o 3-4 GB respectivamente.
- GPU recomendadas: A100 o H100 para despliegue en servidor; en consumer, una RTX 4090 (24 GB) lo ejecuta con holgura en bfloat16, y una RTX 3090 o 4080 (16 GB) tambien deberia poder cargarlo.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bfloat16; con cuantizacion podria entrar en GPUs de 8 GB.
- Despliegue: transformers (formato nativo); vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta variante, aunque al ser compatible con transformers es probable que vLLM y TGI funcionen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orange | 5.104.297.539 (clase 2B) | no disponible | Persona persistente multimodal sobre Gemma 4 E2B | Apache 2.0 | Hugging Face (20 descargas) |
| google/gemma-4-E2B-it (base) | clase 2B | no disponible | Multimodal generalista | Gemma (terminos propios) | Hugging Face |
| Modelos de 2B con persona (p. ej. ajustes comunitarios de Llama/Qwen) | ~2B | variable | Persona por fine-tuning | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada; la unica comparacion publicada es contra su propia base Gemma-4-E2B (ver tabla de benchmarks).

## Limitaciones y advertencias

- Sensibilidad a la recuperacion factual: en inferencia aislada responde solo con el contexto que recibe; la recuperacion basada en palabras clave puede fallar con nombres propios poco frecuentes en textos largos.
- Envolvente de razonamiento de 2B: esta optimizado para eficiencia en dispositivo y agencia conductual consistente, no para conocimiento enciclopedico de escala frontier; el QA factual abierto se queda en el 65,0%.
- La integridad epistemica baja ligeramente respecto a la base (98,3% frente a 100,0%) y la seguridad publica tambien (93,0% frente a 94,7%), aunque gana en antisicofancia y rechazo no fundamentado.
- Riesgo de alucinacion: la model card reconoce que los modelos pequenos tienden a inventar detalles plausibles cuando falta evidencia; Orange lo mitiga pero no lo elimina.
- Idiomas soportados y longitud de contexto no documentados: no se puede garantizar un comportamiento multilingue ni un rendimiento optimo en contextos muy largos.
- Metodologia de entrenamiento propietaria: no es posible auditar los datos ni el proceso de alineacion, lo que dificulta evaluar sesgos sistematicos.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Gemma 4 conviene revisar los terminos de la licencia Gemma de la base, que pueden imponer condiciones adicionales.
- Adopcion muy baja (20 descargas, 0 likes) y publicacion reciente: no hay validacion independiente de los resultados declarados.
- Orientado a persona y conversacion: no es la eleccion adecuada para tareas de codigo, matematicas o razonamiento de alta precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/selfembargo/orange
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Perfil del autor: https://huggingface.co/selfembargo
