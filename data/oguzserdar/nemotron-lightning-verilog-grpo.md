# oguzserdar/nemotron-lightning-verilog-grpo

## Resumen

Nemotron 3.5 Lightning Verilog GRPO es un ajuste fino del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B (arquitectura híbrida Nemotron-H, 31.577.940.288 parámetros totales) especializado en la generación de módulos Verilog a partir de una especificación en lenguaje natural. Lo desarrolla el usuario oguzserdar como entrada en la competición White Circle Halo (track ft-nemotron) y parte de su propio modelo previo con SFT (nemotron-lightning-verilog-sft), sobre el que aplica una ronda de GRPO offline con LoRA r16 fusionada en los pesos. El problema que aborda es concreto: producir RTL sintácticamente correcto y funcionalmente válido, con el simulador Icarus Verilog como juez automático de cada respuesta.

La relevancia del modelo está en su metodología más que en su tamaño: el entrenamiento por refuerzo se hace contra la traza del propio modelo base (thinking-on), con recompensa binaria (1.0 si el módulo pasa el simulador, 0.0 en caso contrario), sin usar familias de circuitos de evaluación. Sobre 200 tareas oficiales de 6 familias no vistas durante el entrenamiento, el modelo pasa de 86.0 (base) y 91.3 (SFT) a 99.3 de media, con un intervalo de confianza bootstrap pareado de +0.067 frente al base y +0.040 frente al SFT.

Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la ficha, pensado para investigación en RL aplicado a generación de código HDL y para pipelines de verificación automática de RTL, no para uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida transformer + Mamba, modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible (el nombre del base sugiere 3B activos en un esquema MoE, sin confirmacion en la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento y la evaluacion usan un maximo de 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dominio de uso es Verilog y especificaciones tecnicas) |
| Licencia | openmdw-1.1 (etiquetada como "other" en los metadatos de Hugging Face) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del base NVIDIA Nemotron 3.5 Lightning 30B-A3B en BF16, con 31.577.940.288 parámetros. Sobre esa base se aplicó primero un SFT con LoRA (modelo nemotron-lightning-verilog-sft, revisión 5ea3102a) y después una ronda de GRPO offline con Halo. El adaptador LoRA final (r16, alpha 32, aplicado a las proyecciones de atención, Mamba y expertos) se fusiona en los pesos, dando lugar al checkpoint 176.

El entrenamiento por refuerzo usa 387 grupos y 1.402 completions, todas ellas respuestas del propio modelo base con thinking activado a preguntas de entrenamiento generadas (sin familias de evaluación), muestreadas con el prompt de evaluación. La recompensa es binaria: 1.0 si el módulo pasa por completo el simulador Icarus Verilog, 0.0 en caso contrario, contando como 0.0 cualquier respuesta truncada. Las respuestas que superan el límite de 16.384 tokens se descartan del entrenamiento. La receta es GRPO offline con pérdida DAPO, ventajas normalizadas por z-norm, KL de 0.015 frente a la referencia sin adaptador, learning rate 1.5e-5, 2 épocas y 176 pasos sobre una única GPU H200. La configuración está en `competition/verilog/configs/offline-grpo-lightning-verilog-lora-h200.yaml`.

## Capacidades

- Generación de módulos Verilog a partir de una especificación en lenguaje natural, con verificación funcional mediante simulación con Icarus Verilog.
- Razonamiento multi-paso con modo thinking activado (la evaluación se hace con thinking on, temperatura 1.0 y top_p 0.95).
- Generación de código HDL orientada a RTL, no a software de propósito general.
- Conversacional (tag `conversational` en los metadatos), aunque el caso de uso principal es la generación de un artefacto de código.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No hay evidencia en la información disponible de soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Generación automática de RTL en flujos de diseño: dado un documento de especificación de un módulo (contador, FSM, ALU, interfaz de bus), el modelo produce el Verilog y el pipeline lo valida con Icarus Verilog antes de aceptarlo, usando la recompensa binaria como criterio de gate.
- Verificación y testbench asistido: el modelo puede generar módulos de prueba y variantes de un diseño para alimentar un banco de pruebas automático, reduciendo el trabajo manual de escribir estímulos.
- Investigación en RL para código: sirve como referencia reproducible de un pipeline GRPO offline con recompensa de simulador, útil para estudiar el efecto del RL sobre un SFT previo y para replicar la receta en otros dominios HDL.
- Prototipado rápido de circuitos en docencia: estudiantes pueden describir un circuito en lenguaje natural y obtener un módulo Verilog simulable, con la ventaja de que la corrección se comprueba objetivamente con el simulador.
- Generación de variantes de diseño para exploración de espacio: producir múltiples implementaciones de un mismo módulo (distintas codificaciones de FSM, distintos anchos de datos) y filtrarlas por simulación para comparar área o latencia estimadas.
- Integración en CI de proyectos hardware: como paso de generación de código en un pipeline que compila y simula cada propuesta, el modelo aporta borradores que el ingeniero revisa, no código listo para tape-out.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 200 tareas oficiales (semillas s1234, s2234, s3234) y 213 tareas de desarrollo, con 6 familias de circuitos no vistas en entrenamiento, thinking on, temperatura 1.0, top_p 0.95 y 32.768 tokens máximos, una respuesta por tarea. La métrica es el número de tareas superadas (de 200 en oficial y 213 en dev).

| Modelo | oficial s1234 | oficial s2234 | oficial s3234 | media oficial | dev s1234 |
|---|---|---|---|---|---|
| Base (NVIDIA Nemotron 3.5 Lightning 30B-A3B) | 85 | 87 | 86 | 86.0 | 102 |
| SFT (entrada previa) | 92 | 90 | 92 | 91.3 | 110 |
| Este modelo (GRPO) | 104 | 96 | 98 | 99.3 | 121 |

Bootstrap pareado por ítem con 10.000 remuestras sobre el conjunto oficial: frente al base, +0.067 [+0.017, +0.117]; frente al SFT, +0.040 [-0.002, +0.082], intervalo que incluye el cero. El autor señala como limitación que aumentan las respuestas truncadas: 122 de 600 en oficial frente a 82 de 599 del modelo SFT.

## Requisitos de hardware

- El repositorio ocupa 63,2 GB en safetensors BF16, coherente con 31.577.940.288 parámetros; la inferencia en BF16 requiere del orden de 63 GB solo para pesos, más caché KV y activaciones.
- GPU de datacenter recomendadas: H200 (usada en el entrenamiento), H100 80 GB o A100 80 GB. En una GPU de 80 GB cabe en BF16 con margen limitado para contexto largo.
- En GPU de consumo no cabe en BF16: una RTX 4090 de 24 GB necesitaría cuantización agresiva (4 bits o inferior), no documentada en la información disponible.
- Opciones de despliegue: transformers (librería declarada), endpoints de Hugging Face (tag `endpoints_compatible`); no hay confirmación de soporte de vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles. El entrenamiento se hizo con 176 pasos en una H200 y la evaluación con hasta 32.768 tokens por respuesta, lo que implica generaciones largas en el modo thinking.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (oficial, media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GRPO) | 31,58 B | no disponible (eval. a 32.768) | 99,3 / 200 | openmdw-1.1 | Hugging Face, 0 descargas |
| nemotron-lightning-verilog-sft | 31,58 B | no disponible | 91,3 / 200 | no disponible | Hugging Face |
| NVIDIA Nemotron 3.5 Lightning 30B-A3B (base) | 31,58 B | no disponible | 86,0 / 200 | no disponible | Hugging Face (nvidia) |

No se dispone de datos de otros modelos de generación de Verilog comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste sobre un modelo generalista y entrenado con trazas propias, puede reproducir los sesgos del base.
- Riesgo de alucinación: alto en el sentido de generar módulos que compilan pero no cumplen la especificación; por eso el propio autor usa un simulador como juez y la recompensa es binaria.
- Truncamiento: 122 de 600 respuestas oficiales alcanzan el límite de 32.768 tokens, frente a 82 de 599 del SFT; el modelo tiende a razonamientos más largos y a agotar el presupuesto de contexto.
- La mejora frente al SFT no es concluyente: el intervalo bootstrap [+0.040, -0.002, +0.082] incluye el cero, por lo que la ventaja sobre el SFT no está establecida con significación estadística.
- Dominio estrecho: Verilog y RTL; no está pensado para código de software general, matemáticas, visión ni tareas multilingües.
- Licencia openmdw-1.1: conviene revisar sus términos antes de uso comercial; los metadatos la etiquetan como "other".
- Sin datos de idiomas soportados ni de cuantizaciones probadas; el despliegue en producción exigiría validación propia.
- Modelo con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oguzserdar/nemotron-lightning-verilog-grpo
- Modelo SFT previo: https://huggingface.co/oguzserdar/nemotron-lightning-verilog-sft
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de SFT: https://huggingface.co/datasets/oguzserdar/nemotron-lightning-verilog-sft-data
- Writeup de la entrada: https://huggingface.co/spaces/oguzserdar/halo-verilog-lightning
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
