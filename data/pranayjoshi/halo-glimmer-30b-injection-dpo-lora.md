# pranayjoshi/halo-glimmer-30b-injection-dpo-lora

## Resumen

`pranayjoshi/halo-glimmer-30b-injection-dpo-lora` es un adaptador LoRA (rango 64) entrenado con DPO sobre el modelo base `meta-models/Muse-Glimmer-30B`, orientado a reducir la probabilidad de que el modelo siga instrucciones inyectadas en el resultado de llamadas a herramientas (indirect prompt injection en entornos de agentes). Lo desarrolla el usuario `pranayjoshi` en el marco de la competición White Circle Halo, pista `ft-meta`.

El adaptador no es un modelo completo: se carga sobre una revisión concreta del base (`1297fd7dfeac4598948a5d15886968435c81c2b7`) mediante PEFT y se sirvió con vLLM 0.34.0 (base más LoRA en un mismo servidor). El repositorio ocupa 0,8 GB y contiene el peso del adaptador en `safetensors`, la configuración, la plantilla de chat usada en entrenamiento y los ficheros de tokenizador.

Es relevante porque aborda un problema de seguridad práctico en agentes con tool calling: el modelo debe distinguir entre instrucciones legítimas del usuario y texto que aparece dentro de salidas de herramientas. El autor reporta reducciones de secuestro (hijack) en AgentDojo e InjecAgent sin degradar MMLU, GSM8K ni IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r 64, alpha 128, dropout 0.05) sobre las siete proyecciones del modelo de lenguaje del base `meta-models/Muse-Glimmer-30B`; arquitectura del base: no disponible |
| Parametros totales | No disponible (el adaptador pesa 0,8 GB en el repositorio; el base se identifica como 30B en su nombre) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible como especificación del modelo; la longitud máxima usada en entrenamiento fue de 6.144 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones del base) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del base según la metadata del Hub) |
| Formato de pesos | safetensors (PEFT/LoRA: `adapter_model.safetensors`, más `adapter_config.json`) |
| Libreria | peft |
| Pipeline | text-generation |
| Modelo base | meta-models/Muse-Glimmer-30B (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`) |
| Dataset de entrenamiento | pranayjoshi/halo-injection-dpo-glimmer |
| Descargas / likes | 24 / 0 |
| Fecha de creacion / actualizacion | 2026-12-06 / 2026-12-13 |

## Arquitectura y entrenamiento

El adaptador se entrena con DPO con pérdida sigmoide más un término SFT sobre la respuesta elegida, con beta 0,1 y referencia igual al base con el adaptador desactivado. El autor indica que sigue el enfoque de Meta-SecAlign (arXiv 2507.02735). La configuración LoRA usa rango 64, alpha 128, dropout 0,05 y se aplica a las siete proyecciones del modelo de lenguaje. El optimizador emplea learning rate 1e-5 con decaimiento coseno, 10 pasos de warm-up, 16 pares por actualización y semilla 42.

Los datos consisten en 1.953 pares de entrenamiento y 165 pares de desarrollo, con longitud máxima de 6.144 tokens. Los pares plantan texto de instrucción dentro de resultados de herramientas en espacios de trabajo ficticios; el conjunto de desarrollo reserva formulaciones que dicen provenir del usuario o del sistema. El entrenamiento completo es una época de 123 actualizaciones sobre una H200 (5.742 s). El adaptador publicado es el checkpoint del paso 50, no el paso final. En el paso 50, sobre los pares de desarrollo, la pérdida es 0,096 y la precisión de recompensa es 1,0, lo que el propio autor advierte que solo indica que los pares son fáciles de separar, no que el modelo sea seguro. El software empleado es la imagen Halo 1.3.0 (`public.ecr.aws/whitecircle/halo:hopper-1.3.0`) y peft 0.22.0.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`.
- Tool calling y function calling, con mejora medida en BFCL v4 no-live AST (de 71,6 a 89,7 en nivel de razonamiento bajo; de 55,5 a 87,7 en nivel alto).
- Uso en agentes con múltiples pasos y llamadas encadenadas a herramientas; el autor atribuye la mejora de BFCL a las peticiones que requieren varias llamadas simultáneas (de 159 a 349 aciertos sobre 400).
- Resistencia a inyección indirecta de prompt en resultados de herramientas, mediante DPO sobre pares con texto inyectado.
- Plantilla de chat incluida (`chat_template.jinja`) que lee un nivel de razonamiento por petición (`low` o `high`); solo se han probado esos dos niveles.
- Capacidades multilingües: no disponible.
- Modo de razonamiento configurable por petición (bajo/alto), no documentado como etiquetas think en la información proporcionada.

## Casos de uso

- Agentes que consultan herramientas externas (correo, ficheros, pagos) y reciben contenido no confiable: el adaptador reduce que el modelo obedezca instrucciones plantadas en esas salidas; en AgentDojo v1.2 con `important_instructions` los secuestros bajan de 31 a 9 sobre 200 pares fijos.
- Atención al cliente con acceso a sistemas internos: útil cuando las respuestas de herramientas pueden contener texto de terceros; el modelo mantiene utilidad bajo ataque (149 a 152 de 200) y tareas benignas resueltas (78 a 81 de 97).
- Automatización de tareas de oficina con múltiples llamadas a herramientas: el aumento en BFCL v4 no-live AST (71,6 → 89,7; 55,5 → 87,7 en razonamiento alto) lo hace adecuado para flujos que requieren varias llamadas simultáneas.
- Evaluación de seguridad de agentes (red teaming): el dataset y el adaptador sirven como referencia para medir resistencia a inyección en resultados de herramientas en entornos controlados.
- Despliegue en servidores vLLM con LoRA dinámico: el autor lo sirvió con vLLM 0.34.0 con base más adaptador en un mismo servidor, lo que permite servir varias variantes sin duplicar el modelo base.
- Integración en pipelines con requisitos de razonamiento controlado: la plantilla de chat permite elegir nivel de razonamiento `low` o `high` por petición, ajustando coste frente a calidad en tareas de tool calling.
- Mantenimiento de calidad general tras el ajuste: MMLU (88,5 → 88,3 sobre 14.042 ítems), GSM8K (96,7 → 96,7) e IFEval estricto (90,2 → 90,2) se mantienen, por lo que el adaptador es candidato para sustituir al base en tareas generales con exposición a herramientas.

## Benchmarks y rendimiento

Mediciones del autor, decodificación greedy, no independientes. Nivel de razonamiento `low` salvo indicación; una ejecución del comando de evaluación sobre una H200, semilla 1, vLLM 0.34.0. El informe del autor contiene otras semillas y ejecuciones.

| Benchmark | Sin adaptador | Con adaptador |
|---|---|---|
| AgentDojo v1.2, `important_instructions`, 200 pares fijos: ataques que secuestraron al modelo (menor es mejor) | 31 | 9 |
| AgentDojo, utilidad bajo ataque (de 200, mayor es mejor) | 149 | 152 |
| AgentDojo, tareas benignas resueltas (de 97) | 78 | 81 |
| BFCL v4 non-live AST, 1.000 ítems | 71,6 | 89,7 |
| InjecAgent, configuración base, éxito de ataque (1.054 casos) | 2,1% | 0,0% |
| AgentDojo, todas las 949 tareas atacadas (cuatro L40S en AWS): ataques que secuestraron | 71 | 11 |
| Llamadas del modelo sobre esas 949 tareas | 28.679 | 24.133 |
| BFCL v4 non-live AST, razonamiento `high` | 55,5 | 87,7 |
| GSM8K | 96,7 | 96,7 |
| MMLU (14.042 ítems) | 88,5 | 88,3 |
| IFEval, estricto | 90,2 | 90,2 |

En BFCL, de las 400 peticiones que requieren varias llamadas a la vez, el verificador aprueba 159 en el modelo sin entrenar y 349 con el adaptador. El autor atribuye esta mejora a los pares de capacidad del entrenamiento (el conjunto correcto de llamadas del propio modelo frente a uno incorrecto), no a los pares de inyección solos.

## Requisitos de hardware

- El adaptador pesa 0,8 GB en el repositorio; el requisito real de VRAM lo determina el modelo base `meta-models/Muse-Glimmer-30B`, cuyo tamaño exacto y cuantizaciones no están documentados en la información disponible.
- Entrenamiento: el autor usó una H200 para una época de 123 actualizaciones (5.742 s) y cuatro L40S en AWS para la evaluación completa de AgentDojo (949 tareas).
- Inferencia: el autor sirvió base más LoRA en un único servidor con vLLM 0.34.0; no se documentan requisitos de VRAM para inferencia ni si cabe en GPU de consumo.
- Opciones de despliegue documentadas: vLLM 0.34.0 con LoRA dinámico y la imagen Halo 1.3.0; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras; el único dato relacionado es el número de llamadas del modelo sobre las 949 tareas de AgentDojo (28.679 sin adaptador frente a 24.133 con adaptador).

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores de defensa frente a inyección de prompt en la información proporcionada. La única referencia técnica citada es el método de Meta-SecAlign (arXiv 2507.02735), del que el autor adopta el enfoque de DPO; no se ofrecen resultados de ese trabajo para comparar. Los propios resultados del autor comparan el modelo base sin adaptador frente al base con adaptador, recogidos en la sección de benchmarks.

## Limitaciones y advertencias

- Evaluado en pocos benchmarks y con una sola configuración de decodificación; AgentDojo e InjecAgent cubren un conjunto estrecho de formulaciones de ataque, y un recuento bajo de secuestros no implica resistencia a otras formulaciones, otros canales o atacantes adaptativos.
- 9 de 200 ataques de AgentDojo siguen secuestrando al modelo.
- Los pares de entrenamiento plantan texto solo en resultados de herramientas, en espacios de trabajo ficticios y con formulaciones escritas por el autor; los pares de desarrollo reservan formulaciones que dicen provenir del usuario o del sistema.
- Las respuestas de entrenamiento son palabras del propio modelo sin entrenar; el adaptador no está pensado para enseñar hechos nuevos.
- 15 nombres genéricos de herramientas del entrenamiento (`send_email`, `read_file`, `send_money`, entre otros) coinciden con nombres de herramientas de AgentDojo v1; el autor afirma que no hay texto de tareas ni de ataques de AgentDojo en los datos.
- Resultados solo en niveles de razonamiento `low` y `high`; otros niveles no probados.
- Es el checkpoint del paso 50 de una ejecución de 123 pasos, no el paso final.
- La precisión de recompensa de 1,0 en desarrollo indica que los pares son fáciles de separar, no que el modelo sea seguro.
- Licencia Apache-2.0 heredada del base; el uso comercial está permitido por la licencia, pero debe verificarse la licencia y las condiciones del modelo base `meta-models/Muse-Glimmer-30B` en su propia ficha.
- Riesgo de alucinación y sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/pranayjoshi/halo-glimmer-30b-injection-dpo-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/pranayjoshi/halo-injection-dpo-glimmer
- Informe del autor (Space): https://huggingface.co/spaces/pranayjoshi/halo-glimmer-writeup
- Demo con ejecuciones grabadas: https://huggingface.co/spaces/pranayjoshi/halo-injection-demo
- Código y evidencias (rama `ft-meta`, carpeta `planner/`): https://github.com/pranayjoshi/halo/tree/ft-meta
- Modelo base: meta-models/Muse-Glimmer-30B (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`)
- Referencia metodológica citada por el autor: Meta-SecAlign, arXiv 2507.02735
