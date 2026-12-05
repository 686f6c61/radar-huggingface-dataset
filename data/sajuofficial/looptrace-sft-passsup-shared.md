# sajuofficial/looptrace-sft-passsup-shared

## Resumen

looptrace-sft-passsup-shared es un adaptador PEFT (LoRA) entrenado mediante ajuste fino supervisado (SFT) sobre el modelo base thinkingmachines/TML-d24-varloop-research. Lo publica el usuario sajuofficial en Hugging Face y está concebido específicamente para la competición White Circle Halo, en la pista ft-inkling bajo el lema "Depth on demand". El objetivo declarado es el trazado de código sin cadena de pensamiento (no-CoT code tracing): es decir, que el modelo resuelva tareas de seguimiento de ejecución de código sin emitir razonamiento intermedio explícito.

Se trata de un adaptador de bajo rango, no de un modelo completo, por lo que su funcionamiento depende enteramente del modelo base sobre el que se aplica. La información pública disponible es mínima: no se documentan parámetros, contexto, licencia ni idiomas en la model card, y las métricas de adopción (0 descargas, 0 likes) indican que es un artefacto de investigación reciente y de nicho. Su relevancia es, por tanto, acotada al ámbito de la competición y a quienes investigan técnicas de trazado de código con adaptadores eficientes.

Dado que el modelo base es de tipo research y el adaptador está pensado para una tarea muy concreta, conviene tratarlo como material experimental más que como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer; arquitectura del modelo base no detallada |
| Parametros totales | no disponible (adaptador; depende del rango LoRA, no publicado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato habitual de PEFT; no confirmado en la model card) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT que se aplica sobre thinkingmachines/TML-d24-varloop-research. Por la librería declarada (peft) y el etiquetado base_model:adapter, se trata de un ajuste de bajo rango que modifica los pesos del modelo base sin reentrenarlo por completo. La model card no detalla el rango, los módulos objetivo ni la configuración del adaptador.

El entrenamiento es un SFT orientado a una tarea específica: trazado de código sin CoT (no-CoT code tracing). El nombre del repositorio (passsup-shared) y la referencia a la pista ft-inkling sugieren una variante de ajuste fino compartido dentro del marco de la competición. No se publican datos sobre volumen de tokens de entrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO. La innovación declarada es el modo "Depth on demand": obtener trazabilidad profunda sin generar cadenas de razonamiento explícitas.

## Capacidades

- Trazado de ejecución de código sin cadena de pensamiento (no-CoT code tracing), la capacidad central para la que fue entrenado.
- Razonamiento sobre ejecución paso a paso de fragmentos de código, inferido a partir de la tarea de la competición.
- Herencia de las capacidades del modelo base thinkingmachines/TML-d24-varloop-research, no documentadas en la información disponible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Trazado de código en entornos educativos: el adaptador puede señalar el flujo de ejecución de un fragmento sin exponer razonamiento intermedio, útil para correctores automáticos que solo necesitan el resultado del trazado.
- Depuración asistida: dado un programa y una entrada, inferir por dónde pasa la ejecución para localizar divergencias respecto al comportamiento esperado, aprovechando el enfoque no-CoT para respuestas concisas.
- Evaluación de modelos en competiciones de investigación: sirve como referencia reproducible en la pista ft-inkling para comparar estrategias de SFT sobre el mismo modelo base.
- Investigación sobre adaptadores eficientes: al ser un LoRA, permite estudiar cómo un ajuste de bajo rango altera el comportamiento de trazado de un modelo research sin reentrenar el base.
- Generación de trazas para pipelines de test: integrar el adaptador en un banco de pruebas que necesite predicciones de flujo de ejecución sobre funciones pequeñas.
- Prototipado de asistentes de análisis estático: usar el adaptador como componente de un analizador que infiere rutas de ejecución sin depender de razonamiento verbalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base y de la cuantización aplicada, no documentados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar primero el modelo base y aplicar el adaptador; el despliegue con vLLM, TGI o llama.cpp dependerá de si el modelo base es compatible con esos motores (no confirmado). Ollama no está soportado de forma nativa para adaptadores PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación fundamentada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin el modelo base thinkingmachines/TML-d24-varloop-research no es funcional.
- Licencia no especificada: no puede confirmarse el uso comercial; debe verificarse la licencia del modelo base y del adaptador antes de cualquier despliegue.
- Idiomas no documentados: se desconoce el soporte multilingüe real.
- Tarea muy restringida: el ajuste está orientado al trazado de código sin CoT; su rendimiento fuera de ese dominio es incierto.
- Riesgo de alucinación: no evaluado; no hay métricas publicadas que cuantifiquen la fiabilidad del trazado.
- Sesgos: no documentados.
- Adopción nula (0 descargas, 0 likes) y fecha de creación reciente: sin validación comunitaria ni informes independientes.
- Contexto máximo: no disponible; no debe asumirse una ventana amplia para código de gran tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-passsup-shared
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Writeup de la competición: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
