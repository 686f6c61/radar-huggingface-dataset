# qian-gmxew/hybrid-demo

## Resumen

hybrid-demo es un repositorio experimental publicado por el usuario qian-gmxew en Hugging Face bajo el identificador qian-gmxew/hybrid-demo. No se trata de un modelo entrenado ni de un checkpoint listo para producción: la propia model card lo describe como un esqueleto de código ("codebase") para experimentar con una arquitectura híbrida orientada a generación, con una configuración de escala "nano" pensada para inspeccionar cambios de arquitectura antes de lanzar un entrenamiento completo.

El repositorio incluye un script de Python (finetune.py) que contiene la implementación del modelo y un punto de entrada de ejemplo, un config.json con los ajustes de arquitectura, un training_args.json con la receta de experimento por defecto y un model.safetensors que, según el autor, es un checkpoint de inicialización válido para pruebas de humo ("smoke tests") y no un modelo entrenado ni evaluado con benchmarks.

Su relevancia es, por tanto, la de un artefacto de investigación y andamiaje técnico: sirve para estudiar decisiones de diseño concretas (atención flash, fusión por concatenación con MLP, activación swish, normalización instancenorm) y para montar comparativas controladas con líneas base de capacidad equivalente. No debe confundirse con un modelo de lenguaje desplegable: el tamaño real de los pesos en safetensors es de 33.088 parámetros, es decir, unos 33 mil parámetros, no millones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid (hibrida, segun la model card) |
| Parametros totales | 33.088 (dato real de safetensors) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | bsd-3-clause |
| Formato de pesos | safetensors (repo con pytorch; no se indica GGUF) |

Otros datos de la model card: escala "nano", atención "flash", fusión "concat mlp", activación swish, normalización instancenorm. Receta de experimento por defecto: optimizador sgd con planificador polinómico ("polynomial").

## Arquitectura y entrenamiento

La arquitectura se declara como "Hybrid", con atención de tipo flash, fusión mediante concatenación seguida de MLP, activación swish y normalización instancenorm. La model card no detalla la composición interna de la hibridación (por ejemplo, qué proporción de capas atencionales frente a otros mecanismos), ni el número de capas, ni las dimensiones de los estados ocultos; esos datos solo estarían en config.json, que no se ha proporcionado en la información disponible.

No hay evidencia de entrenamiento: el autor afirma explícitamente que model.safetensors es un checkpoint de inicialización para pruebas de humo y que no se presenta como un checkpoint entrenado con benchmarks. No se documentan tokens de entrenamiento, composición del dataset, ni fases de RLHF o DPO. La receta incluida (sgd con planificador polinómico) se describe como valores de partida del script, no como resultado de una ejecución completada. La model card recomienda, para una evaluación significativa, entrenar todas las líneas base con la misma exposición de datos, presupuesto de ajuste y semillas aleatorias.

## Capacidades

- No se declaran capacidades funcionales verificadas: el repositorio es un andamiaje experimental, no un modelo entrenado.
- Generación de texto: el tag "generation" y el nombre del proyecto lo orientan a tareas de generación, pero sin checkpoint entrenado no hay capacidad demostrada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Uso previsto según el autor: inspección de cambios de arquitectura y pruebas de humo antes de un entrenamiento completo.

## Casos de uso

- Estudio de decisiones de arquitectura: usar finetune.py y config.json para inspeccionar cómo se combinan atención flash, fusión concat-MLP, swish e instancenorm antes de comprometer recursos en un entrenamiento completo.
- Pruebas de humo de pipelines de entrenamiento: el checkpoint de inicialización permite verificar que el código de carga, el bucle de entrenamiento y el guardado de pesos funcionan sin errores antes de escalar.
- Comparativas controladas de líneas base: la model card propone evaluar con un conjunto de validación específico de la tarea, al menos tres semillas y una línea base de capacidad equivalente; el repositorio sirve como plantilla para ese protocolo.
- Docencia e investigación reproducible: útil para ilustrar cómo se documenta una receta de experimento (training_args.json) y se separan los resultados de los valores por defecto del script.
- Desarrollo de adaptadores de carga: al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito; el repositorio sirve para desarrollar y probar ese adaptador.
- Prototipado de variantes híbridas: punto de partida para modificar la fusión o la normalización y medir el impacto con un conjunto de validación propio, manteniendo registro de logs y versiones de entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no se reclama ninguna puntuación de benchmark en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: con 33.088 parámetros, el checkpoint cabe holgadamente en cualquier GPU consumer e incluso en CPU; no se dispone de estimaciones oficiales de VRAM porque no hay un modelo entrenado que desplegar.
- GPU recomendadas: no aplica para el checkpoint de inicialización; cualquier GPU con soporte PyTorch sirve para las pruebas de humo.
- ¿Cabe en GPU consumer? Sí, con enorme margen, dado el tamaño real de los pesos.
- Opciones de despliegue: el autor indica que, al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no identifica modelos comparables y su naturaleza (esqueleto experimental de 33.088 parámetros sin entrenamiento) no encaja en ninguna categoría estándar de modelos de lenguaje publicados.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado ni auditado en robustez, equidad o transferencia de dominio; el propio autor lo califica de punto de partida experimental.
- No hay resultados de benchmarks ni métricas de tarea publicadas; cualquier cifra de rendimiento atribuida a este repositorio sería inventada.
- El tamaño real de los pesos (33.088 parámetros) es incompatible con un uso generativo práctico; no es un modelo de lenguaje funcional.
- Sesgos conocidos: no evaluados; al no haber entrenamiento, no hay caracterización de sesgos.
- Riesgo de alucinación: no evaluado, pero irrelevante en la práctica al no existir un modelo entrenado desplegable.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas soportados.
- Licencia bsd-3-clause: permisiva para uso comercial, pero el autor advierte de revisar por separado los términos de los datos de origen cuando el repositorio se use con conjuntos de datos externos.
- Para producción: no apto. Cualquier resultado de un futuro checkpoint entrenado debe documentarse por separado de los valores por defecto incluidos aquí.

## Enlaces

- Hugging Face: https://huggingface.co/qian-gmxew/hybrid-demo
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
