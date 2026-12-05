# speakleash/Bielik-11B-v3.2-Instruct-AWQ

## Resumen

Bielik-11B-v3.2-Instruct-AWQ es la version cuantizada en 4 bits mediante AWQ (Activation-aware Weight Quantization) del modelo Bielik-11B-v3.2-Instruct, desarrollado por SpeakLeash, un proyecto abierto de la comunidad polaca de IA. El modelo base es un transformer decoder-only de 11.168.796.672 parametros (aproximadamente 11,17 mil millones) afinado para seguir instrucciones, y esta cuantizacion reduce el peso del repositorio a unos 6,2 GB, lo que facilita su despliegue en hardware mas modesto sin renunciar al soporte multilingue original.

La relevancia de esta variante radica en que mantiene la cobertura de mas de 50 idiomas del modelo original (con especial enfasis en polaco e ingles, pero incluyendo espanol, aleman, frances, chino, arabe y un largo etcetera) mientras reduce los requisitos de VRAM. Al estar publicada bajo licencia Apache 2.0, es apta para uso comercial. El formato de pesos es safetensors con cuantizacion AWQ de 4 bits, gestionado mediante la libreria compressed-tensors.

Esta ficha se centra en la version AWQ; los detalles de entrenamiento, dataset y benchmarks corresponden al modelo base Bielik-11B-v3.2-Instruct, ya que la model card de la cuantizacion no aporta informacion adicional sobre esos aspectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama), cuantizado con AWQ 4 bits |
| Parametros totales | 11.168.796.672 (~11,17 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | AWQ 4 bits (unica variante publicada en este repo) |
| Idiomas soportados | Mas de 50: pl, en, es, de, fr, it, pt, nl, ru, uk, cs, sk, sl, hr, sr, bs, bg, mk, ro, hu, el, tr, ar, he, fa, hi, id, vi, ja, ko, zh, ka, kk, az, hy, be, ca, gl, eu, cy, ga, gd, lb, mt, is, fo, da, no, sv, fi, et, lt, lv, la, cnr, hbs y multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (AWQ, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Llama con aproximadamente 11,17 mil millones de parametros, afinado para instrucciones (Instruct). La version aqui descrita aplica cuantizacion AWQ de 4 bits sobre los pesos del modelo base, una tecnica que protege los canales de activacion mas relevantes durante la cuantizacion para preservar la calidad del modelo original. Los pesos se empaquetan en safetensors y se gestionan con la libreria compressed-tensors, lo que permite cargarlos en frameworks compatibles con vLLM y otros motores de inferencia modernos.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones especificas de decodificacion (como decodificacion especulativa) ni mecanismos de atencion alternativa. El enfasis del proyecto SpeakLeash esta en la cobertura multilingue amplia, con especial atencion al polaco, y en la apertura de datos y pesos.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en mas de 50 idiomas, con especial solidez en polaco e ingles.
- Razonamiento conversacional multi-turno y respuesta a preguntas.
- Generacion y explicacion de codigo (capacidad heredada del modelo base, aunque no se documentan benchmarks especificos en esta variante).
- Capacidades multilingues amplias: cubre lenguas eslavas, germanicas, romanicas, asiaticas y otras (arabe, hindi, japones, coreano, chino, etc.).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Vision o audio: no soportado (modelo exclusivamente de texto segun la informacion disponible).

## Casos de uso

- Atencion al cliente multilingue: el modelo puede gestionar conversaciones en espanol, polaco, ingles, aleman y otros idiomas europeos, lo que permite desplegar un unico modelo para mercados con varios idiomas sin necesidad de multiples sistemas.
- Traduccion y localizacion de contenidos: su cobertura de mas de 50 idiomas lo hace adecuado para pipelines de traduccion automatica o post-edicion en entornos editoriales y de marketing.
- Asistentes internos para empresas del este de Europa: el enfasis en polaco y lenguas eslavas lo convierte en una opcion practica para herramientas corporativas en Polonia, Republica Checa, Eslovaquia o los Balcanes.
- Generacion de documentacion tecnica: puede redactar y resumir documentacion en varios idiomas, aprovechando su capacidad de seguir instrucciones y su contexto conversacional.
- Prototipado rapido en GPUs de consumo: gracias a la cuantizacion AWQ 4 bits y sus ~6,2 GB de pesos, es viable ejecutarlo en tarjetas con 8-12 GB de VRAM para pruebas y demos.
- Chatbots de soporte en produccion con vLLM: el formato compressed-tensors/AWQ es compatible con motores de inferencia de alto rendimiento, lo que permite servir el modelo con throughput razonable en una sola GPU.
- Analisis y resumen de textos en varios idiomas: util para procesar corpus multilingues, extraer informacion o clasificar documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion AWQ 4 bits, los pesos ocupan aproximadamente 6,2 GB; se recomienda al menos 8 GB de VRAM para inferencia con contexto moderado y 12-16 GB para contextos largos o lotes mayores.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para entornos de consumo; A10G, L4, A100 o H100 para produccion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070), siempre que se ajuste el tamano de contexto.
- Opciones de despliegue: vLLM (soporta AWQ y compressed-tensors), llama.cpp (requiere conversion a GGUF, no incluida en este repo), TGI (compatibilidad con AWQ sujeta a version), y frameworks de Hugging Face Transformers con soporte AWQ.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-Instruct-AWQ | ~11,17 B | no disponible | Apache 2.0 | safetensors AWQ 4 bits | Version cuantizada, ~6,2 GB, multilingue (50+ idiomas) |
| Bielik-11B-v3.2-Instruct | ~11,17 B | no disponible | Apache 2.0 | safetensors (FP16/BF16) | Modelo base sin cuantizar, mayor VRAM |
| Otros modelos Llama-3.1-8B-Instruct | ~8 B | 128K | Llama 3.1 Community | safetensors, GGUF | Menos idiomas europeos del este, licencia mas restrictiva |
| Mistral-7B-Instruct-v0.3 | ~7,2 B | 32K | Apache 2.0 | safetensors, GGUF | Menor cobertura multilingue, sin enfasis en polaco |

La comparativa con Llama-3.1-8B y Mistral-7B se ofrece como referencia de categoria (modelos instruct de ~7-11 B); los datos de contexto de esos modelos son los publicos habituales, mientras que para Bielik no se dispone de ese dato en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion AWQ 4 bits puede introducir una ligera degradacion en la calidad respecto al modelo base en tareas de razonamiento complejo o generacion de codigo; conviene validar en el caso de uso concreto.
- No se dispone de informacion sobre sesgos especificos del modelo; como todo LLM entrenado con datos web, es probable que herede sesgos de genero, culturales y geograficos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no debe usarse como fuente de verdad sin verificacion en dominios sensibles (medicina, legal, finanzas).
- La longitud de contexto no esta documentada en la informacion proporcionada; se desconoce si soporta ventanas largas y como se comporta mas alla de cierta longitud.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base puede estar sujeto a las condiciones de los datos de entrenamiento originales; se recomienda revisar la model card del modelo base.
- El rendimiento en idiomas distintos del polaco e ingles puede ser desigual; el espanol esta soportado pero no es el idioma principal de entrenamiento.
- No se documentan capacidades de tool calling ni de agentes, por lo que integrarlo en pipelines con function calling requerira validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct-AWQ
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Organizacion SpeakLeash: https://huggingface.co/speakleash
- Proyecto SpeakLeash: https://speakleash.org
- Repositorio del proyecto Bielik (GitHub): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
