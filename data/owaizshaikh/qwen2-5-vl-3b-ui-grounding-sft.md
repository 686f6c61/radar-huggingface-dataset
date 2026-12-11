# OwaizShaikh/Qwen2.5-VL-3B-UI-Grounding-SFT

## Resumen

Qwen2.5-VL-3B-UI-Grounding-SFT es un adaptador LoRA (PEFT) de ajuste supervisado (SFT) construido sobre el modelo vision-lenguaje Qwen2.5-VL-3B-Instruct de Alibaba Qwen. Lo desarrolla OwaizShaikh y su proposito concreto es el *grounding* de elementos de interfaz: dada una captura de pantalla y una descripcion textual de un control (un boton, un campo de formulario, una etiqueta de accion), el modelo devuelve coordenadas de caja delimitadora en formato JSON estructurado `{"bbox": [x1, y1, x2, y2], "label": "..."}`.

El modelo no es un modelo completo, sino un adaptador de aproximadamente 0,1 GB que se carga junto al modelo base de 3B parametros. Esta pensado para integrarse en agentes de uso de ordenador (Computer Use Agents), pipelines de pruebas automatizadas de UI y flujos RPA donde se necesita traducir instrucciones en lenguaje natural a coordenadas accionables sobre la pantalla. Su relevancia radica en la ligereza: al apoyarse en un base de 3B, puede ejecutarse en GPUs de consumo y desplegarse en entornos con recursos limitados, algo que los modelos de grounding de mayor tamano no permiten.

El ajuste se realizo con QLoRA en 4 bits (NF4) sobre una GPU T4 de Google Colab, con un conjunto de datos sintetico pequeno de capturas de UI. La licencia es Apache 2.0, heredada del modelo base, y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer vision-lenguaje Qwen2.5-VL-3B-Instruct |
| Parametros totales | 3B (modelo base); adaptador de ~0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | QLoRA 4 bits NF4 para el entrenamiento; el adaptador se puede combinar con el base en fp16 o cuantizado |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un transformer multimodal que procesa imagenes y texto para generar respuestas. La innovacion del ajuste no esta en la arquitectura del base, sino en la especializacion: se entreno con QLoRA en 4 bits (NF4) para que, ante un prompt que describe un elemento de UI y una captura de pantalla, el modelo genere exclusivamente JSON con la caja delimitadora y la etiqueta del elemento. El entrenamiento se realizo en una unica GPU T4 de Google Colab, lo que condiciona el tamano y la diversidad del dataset.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el conjunto de datos es sintetico y pequeno, y recomienda ampliar el ajuste fino con capturas reales anotadas antes de llevar el modelo a produccion. La innovacion practica es el formato de salida estructurado y parseable, disenado para ser consumido directamente por automatizaciones.

## Capacidades

- Localizacion de elementos de UI en capturas de pantalla y devolucion de coordenadas `[x1, y1, x2, y2]` en JSON.
- Extraccion estructurada de etiquetas junto a la caja delimitadora.
- Procesamiento de imagen y texto de forma conjunta (image-text-to-text).
- Generacion de salidas parseables pensadas para automatizacion y parsing posterior.
- Capacidad conversacional heredada del modelo base Qwen2.5-VL-3B-Instruct.
- Soporte de tool calling y funciones: no disponible en la informacion proporcionada para el adaptador.
- Capacidades de agente multi-paso: no documentadas para el adaptador; el autor lo situa como componente de agentes de uso de ordenador.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision avanzada o audio: no disponible; el adaptador se centra en grounding visual de UI.

## Casos de uso

- Automatizacion de pruebas de UI: el modelo recibe una captura de la aplicacion y la descripcion de un control ("boton Enviar pedido") y devuelve sus coordenadas para que el framework de testing haga clic en el lugar correcto, reduciendo selectores fragiles basados en DOM.
- Agentes de uso de ordenador (CUA): integrado como modulo de percepcion que traduce instrucciones en lenguaje natural a coordenadas accionables sobre la pantalla, habilitando flujos de automatizacion de escritorio.
- RPA ligero: en pipelines de robotica de procesos empresariales, el modelo localiza campos de formulario y botones en capturas de sistemas legacy sin API, permitiendo rellenar y enviar formularios de forma automatizada.
- Asistencia a accesibilidad: dado un screenshot, localizar controles descritos por el usuario para guiar interacciones o resaltar elementos en pantallas complejas.
- Demos interactivas y prototipado: el autor ofrece un Space de Gradio para probar predicciones de grounding y validar el comportamiento antes de integrarlo en un producto.
- Extraccion de metadatos de interfaz: generar inventarios de elementos (etiqueta + bbox) a partir de capturas para documentacion, auditoria de UI o generacion de datasets de entrenamiento.
- Verificacion visual en CI/CD: comprobar que un elemento esperado aparece en la posicion correcta tras un despliegue, usando las coordenadas devueltas como asercion geometrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor recomienda evaluar con IoU, Point-in-Box accuracy y validez del JSON sobre un conjunto de test reservado antes de desplegar en produccion.

## Requisitos de hardware

- VRAM estimada: el modelo base de 3B en fp16 requiere aproximadamente 6-8 GB; en cuantizacion de 4 bits puede bajar a unos 3-4 GB. El adaptador anade un consumo marginal (~0,1 GB).
- GPU recomendadas: T4 (entorno usado para el entrenamiento), RTX 3060/4060/4090, A10, L4, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers con PEFT, vLLM (si soporta el base Qwen2.5-VL), llama.cpp/Ollama para variantes cuantizadas del base, TGI y Gradio para demos.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la resolucion de las capturas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-VL-3B-UI-Grounding-SFT | 3B (adaptador LoRA) | no disponible | Grounding de UI y bbox JSON | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| Florence-2 (referenciado por el autor) | no disponible | no disponible | Grounding visual y UI | MIT (segun el proyecto original) | Hugging Face / Space del autor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Diversidad de entrenamiento limitada: el adaptador v1 se entreno con un conjunto sintetico pequeno; la precision en paginas web complejas, apps moviles, dashboards densos o layouts desconocidos es limitada.
- Precision de coordenadas y alucinacion: puede producir bboxes imprecisas o identificar mal elementos solapados o ambiguos, especialmente en capturas de baja resolucion o con mucho ruido visual.
- Sesgos heredados: al ser un adaptador sobre Qwen2.5-VL-3B-Instruct, hereda sesgos, errores de OCR y suposiciones visuales del modelo base.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Uso fuera de alcance: no apto para decisiones medicas, legales, financieras o de seguridad critica sin verificacion humana.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento.
- Recomendacion de validacion: verificar siempre las coordenadas (comprobaciones de limites o revision humana) antes de disparar clics o envios automaticos, y ampliar el ajuste fino con datos anotados reales antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OwaizShaikh/Qwen2.5-VL-3B-UI-Grounding-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Paper Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Paper de referencia (arxiv:1910.09700): https://arxiv.org/abs/1910.09700
- Demo UI Grounding (Space): https://huggingface.co/spaces/OwaizShaikh/florence2-ui-grounding
- Perfil del autor: https://huggingface.co/OwaizShaikh
