# reaperdoesntknow/TopologicalQwen

## Resumen
TopologicalQwen es un modelo de generacion de texto de 1,7B parametros efectivos (2,03B totales en los metadatos del Hub) desarrollado por reaperdoesntknow dentro de la division de investigacion de Convergent Intelligence LLC. Se trata de un estudiante destilado a partir del profesor Qwen3-30B-A3B-Thinking-2507 mediante una metodologia propia denominada Topological Knowledge Distillation (TKD), que descompone la transferencia de conocimiento en tres canales (componente suave, correcciones de salto y correcciones de deriva) en lugar de aplicar unicamente divergencia KL estandar.

El modelo parte de la cadena Qwen3-1.7B, pasa por un SFT sin censura y un refinamiento DISC, y finaliza con la destilacion topologica y el formato conversacional DualMind, en el que la respuesta se estructura en bloques explore, examine y response. Su interes practico radica en que ofrece un modelo pequeno (apto para edge y GPU de consumo) entrenado especificamente con cadenas de razonamiento de fisica, con contexto nativo de 40.960 tokens y licencia Apache 2.0.

La arquitectura es Qwen3ForCausalLM con 28 capas, atencion GQA (16 cabezas Q / 8 KV), tamano oculto 2048 y vocabulario de 151.936 tokens. El repositorio ocupa 4,1 GB en safetensors y acumula 3.125 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.031.739.904 (metadatos del Hub); ~2,03B segun model card, 1,7B efectivos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en la model card (solo se indica BF16/FP16 para inferencia) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano oculto | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Dimension intermedia | 6144 |
| Vocabulario | 151.936 |
| Precision de entrenamiento | FP32 en entrenamiento, BF16/FP16 en inferencia |

## Arquitectura y entrenamiento
El modelo es un transformer causal estandar de Qwen3, con 28 capas, atencion grouped-query y una ventana de 40.960 tokens. La innovacion no esta en la arquitectura sino en el proceso de destilacion: Topological Knowledge Distillation (TKD) trata la distribucion de salida del profesor sobre el flujo de tokens concatenado como una funcion de variacion acotada y la descompone mediante la identidad fundamental del Mallado en tres canales: destilacion suave (componente AC, KL estandar), correcciones de salto (D^j f) en fronteras conceptuales y correcciones de deriva (D^c f) para el componente singular-continuo.

El pipeline consta de cuatro fases: cache de logits del profesor (un unico forward con top-64 de compresion a disco), pasada topologica DISC con deteccion de saltos a umbral 3 sigma y amplificacion 1,25x, ventanas adaptativas de 512 tokens cortadas en posiciones de baja discrepancia (solape 32-128) y destilacion continua con curriculum ordenado en cuatro fases. La perdida aplica pesos por demostracion de 2,25x a 1,1x decrecientes sobre tokens de razonamiento, alpha de KD que sube de 0 a 0,45 (desde el 15% hasta el 45% del entrenamiento), KL con temperatura 2,0, batch efectivo 32 (2 x 16 de acumulacion), LR coseno de 5e-6 a 5e-7, warmup 30 pasos, weight decay 1e-3, grad clip 1,0 y precision BF16 con autocast.

El estudiante es Disctil-Qwen3-1.7B (version sin censura refinada con DISC) y el profesor Qwen3-30B-A3B-Thinking-2507. El dataset son unas 1.599 muestras de cadenas de pensamiento de fisica: 636 de ecuaciones diferenciales, 580 de electromagnetismo, 307 de mecanica teorica y 76 de relatividad general. Cada muestra se reestructura en formato DualMind con bloques explore (derivacion), examine (verificacion y autocritica) y response (respuesta limpia).

## Capacidades
- Generacion de texto y razonamiento con cadenas de pensamiento estructuradas en tres fases (explore, examine, response).
- Razonamiento matematico y fisico guiado, con entrenamiento especifico en ecuaciones diferenciales, mecanica teorica, electromagnetismo y relatividad general.
- Capacidad de autocritica: el bloque examine fuerza al modelo a verificar y adversarialmente cuestionar su propia derivacion antes de sintetizar la respuesta.
- Generacion conversacional con etiquetas de chat del estilo ##USER y estructura de prompts propietaria.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito por la estructura DualMind, sin garantia documentada de integracion con frameworks de agentes.
- Vision y audio: no disponibles.
- Modo de pensamiento: el propio formato DualMind actua como mecanismo de razonamiento explicito.

## Casos de uso
- Tutorizacion de fisica y matematicas a nivel universitario: el modelo separa la derivacion, la revision critica y la respuesta final, lo que permite mostrar al estudiante el proceso completo y detectar errores de razonamiento intermedios.
- Asistencia en resolucion de problemas de ecuaciones diferenciales: entrenado sobre 636 ejemplos de CoT de EDO, puede plantear, derivar y cuestionar soluciones paso a paso dentro de fragmentos acotados por la ventana de 40.960 tokens.
- Generacion de explicaciones autocriticas en pipelines docentes o de evaluacion: el bloque examine permite usar la salida como fuente de deteccion de inconsistencias en primera pasada sin segundo modelo.
- Despliegue en edge: su tamano de 1,7B efectivos y licencia Apache 2.0 lo hacen apto para ejecucion local en portatiles o mini-PCs con GPU integrada o CPU, donde modelos de 30B no caben.
- Prototipado de asistentes tecnicos con requisitos de privacidad: al ejecutarse en local sin llamadas a API externas, se puede integrar en entornos cerrados de analisis de documentos fisicos o ingenieria.
- Investigacion en tecnicas de destilacion: sirve como reproduccion experimental de TKD para validar la metodologia descrita en el paper (DOI: 10.57967/hf/8165) o como estudiante de partida en nuevas cadenas de destilacion.
- Generacion de contenido fisico-tecnico en catalogo o publicacion divulgativa: la estructura explore/examine/response produce borradores revisados internamente, utiles como primer borrador antes de revision humana.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones cuantitativas comparativas.

## Requisitos de hardware
- Inferencia en BF16/FP16: aproximadamente 4,06 GB de pesos mas overhead de activaciones y KV cache; se estima en torno a 5-6 GB de VRAM para contextos moderados.
- Cuantizacion: la model card no lista cuantizaciones oficiales; al ser un modelo Qwen3 con safetensors, en principio es convertible a GGUF y cuantizable por el usuario, aunque no esta documentado.
- GPU recomendadas: para BF16 completa, una RTX 3090/4090 (24 GB) o superior; una RTX 4060 Ti de 16 GB o una RTX 3060 de 12 GB deberian bastar para inferencia con contexto moderado; en cuantizacion 8 bits o 4 bits cabria en GPUs de 8-6 GB.
- Consumer GPU: si, el modelo cabe sin problemas en tarjetas de gama media actuales con cuantizacion, y en BF16 en cualquier GPU de 8 GB o superior.
- Opciones de despliegue: transformers (soporte nativo, incluido en tags: text-generation-inference y endpoints_compatible); llama.cpp/Ollama no aparecen documentados pero son activables mediante conversion a GGUF; vLLM y TGI compatibles por la arquitectura Qwen3.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| TopologicalQwen | 2,03B (1,7B efectivos) | 40.960 | Apache 2.0 | Hub HF, 3.125 descargas | Sin benchmarks publicados |
| Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | Apache 2.0 | Hub oficial | no disponible |
| Qwen3-30B-A3B (profesor) | 30B totales / 3B activos | no disponible en esta ficha | Apache 2.0 | Hub oficial | no disponible |
| Disctil-Qwen3-1.7B (eslabon previo) | ~1,7B | no disponible | no confirmada | Hub HF | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor; al derivar de una version sin censura del estudiante, el filtrado de contenido sensible puede ser limitado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo de 1,7B destilado, la verificacion humana es recomendable en aplicaciones criticas.
- Limitaciones de contexto o idioma: el entrenamiento se limita a ~1.599 muestras de fisica en bloque DualMind, con posible sesgo hacia esa estructura y dominio; los idiomas soportados no estan documentados.
- El prompt debe iniciar con el formato DualMind (bloque explore abierto) para obtener el comportamiento esperado; fuera de ese formato el rendimiento no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial; sin embargo, la model card menciona una cadena de versiones sin censura que puede introducir riesgos regulatorios en algunos contextos.
- La model card usa y expande etiquetas think y estructuras de razonamiento; no debe asumirse que el modelo libera el control de contenido sensible.
- No se publican benchmarks, evaluaciones de seguridad ni reporte de sesgos, por lo que su uso en produccion requiere evaluacion propia.

## Enlaces
- Hugging Face: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Paper (Structure Over Scale): https://doi.org/10.57967/hf/8165
- Estudiante intermedio (Disctil-Qwen3-1.7B): https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base immediate: reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT (ruta del Hub, sin URL completa en la informacion)
