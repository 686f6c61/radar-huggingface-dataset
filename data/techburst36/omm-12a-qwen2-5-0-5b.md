# Techburst36/omm-12a-qwen2.5-0.5b

## Resumen

OMM-12a es un adaptador experimental de tipo LoRA personalizado, desarrollado por Techburst36 dentro del proyecto Open-Menu Model (OMM), que se acopla al modelo base congelado Qwen2.5-0.5B. Su objetivo no es la generacion de texto generica, sino la seleccion eficiente de herramientas (tool calling) en entornos con menus de opciones definidos en tiempo de ejecucion, evitando introducir las descripciones de las herramientas en el prompt. Con solo 16,80 millones de parametros entrenables (3,40 % del modelo base), el adaptador anade tres modulos propietarios: una cabeza sigmoide calibrada para modelar la probabilidad de NULL, un codificador independiente de opciones basado en LoRA y un adaptador de reinyeccion continua.

El modelo resulta relevante como prueba de concepto de "steering" silencioso: es capaz de seleccionar entre 16 herramientas no vistas con un Top-1 del 92,6 % y de inducir seis modos de comportamiento sin ninguna indicacion textual en el prompt, con una tasa diagonal del 97,2 %. Frente a un LoRA convencional con prompt equiparable, reduce el coste de menu de 402,6 tokens a 0 y la latencia de decision de 348,6 ms a 73,8 ms con menus cacheados.

Se trata de un artefacto de investigacion hobbyista, con documentacion asistida por IA y limitaciones reconocidas por el propio autor, entre ellas el fallo del bucle cerrado autonomo (69,3 % frente al umbral pre-registrado del 75 %) y un problema de contaminacion de cache KV en conversaciones multiturno. No es un sustituto directo de PEFT ni un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA personalizado sobre transformer decoder (Qwen2.5-0.5B congelado) con tres modulos propietarios: cabeza sigmoide S2, encoder de opciones B1 y adaptador de reinyeccion R_in |
| Parametros totales | 16,80 M entrenables en el adaptador (3,40 % del base); el backbone Qwen2.5-0.5B permanece congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-0.5B, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, 64,1 MiB, 468 tensores, seed 0) |

## Arquitectura y entrenamiento

El adaptador no sigue el esquema estandar de PEFT. Sobre el backbone Qwen2.5-0.5B congelado se montan tres modulos entrenables. El primero, S2, es una cabeza sigmoide calibrada compuesta por un ctx-LoRA de rango 16 y un sesgo de contexto lineal b(q_t) aplicado sobre la matriz W_vocab congelada, lo que permite asignar masa de probabilidad nativa a la opcion NULL sin competir con el softmax del vocabulario. El segundo, B1, es un encoder de opciones disjunto que aplica opt-LoRA de rango 8 unicamente en las seis capas superiores (18 a 23) y anade cabezas de pooling para codificar las descripciones de herramientas en tiempo de ejecucion sin consumir tokens de prompt de menu. El tercero, R_in, proyecta el vector de la opcion seleccionada en una unica posicion de embedding de entrada que se anexa antes de la decodificacion.

El entrenamiento se realizo con semilla 0 y se valido con tres semillas en el escenario H4. La evaluacion de seleccion de herramientas utiliza 94 herramientas retenidas del dataset Glaive, con tareas de 16 opciones. No se especifican en la informacion el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el autor remite a los registros crudos y al informe del repositorio. La innovacion principal es el "steering" silencioso: los modos de comportamiento se inducen mediante la reinyeccion continua del vector de opcion, sin indicaciones textuales en el prompt.

## Capacidades

- Seleccion de herramientas (tool calling) entre menus de opciones definidos en tiempo de ejecucion, con 0 tokens de prompt de menu.
- Modelado explicito de la opcion NULL mediante cabeza sigmoide calibrada, con AUROC de 0,9888 en casos de prosa y 0,8539 en herramientas eliminadas.
- Codificacion independiente de descripciones de herramientas no vistas en entrenamiento (94 herramientas retenidas de Glaive).
- Steering conductual silencioso: seis modos de comportamiento inducidos sin indicaciones textuales, con descripciones no vistas.
- Generacion de JSON valido en el 95,0 % de los casos evaluados.
- Independencia del orden del menu: diferencia exacta de 0,0 en el orden de las opciones.
- No se documentan capacidades de generacion de texto libre, razonamiento general, codigo, matematicas, vision, audio ni soporte multilingue mas alla de lo que herede del base.

## Casos de uso

- Enrutamiento de herramientas en agentes con catalogos grandes y cambiantes: el encoder B1 permite registrar descripciones en tiempo de ejecucion sin reentrenar ni consumir tokens de prompt, adecuado para plataformas con cientos de herramientas que se actualizan con frecuencia.
- Reduccion de latencia en asistentes con function calling: con menus cacheados, la decision tarda 73,8 ms de media en lote 1 (frente a 348,6 ms del LoRA con prompt), lo que lo hace apto para interfaces conversacionales sensibles a la latencia.
- Deteccion de herramientas inexistentes o fuera de catalogo: la cabeza sigmoide asigna probabilidad nativa a NULL, util para rechazar peticiones que no corresponden a ninguna herramienta disponible (AUROC 0,9888 en prosa).
- Control de comportamiento por configuracion, no por prompt: los seis modos de steering silencioso permiten fijar el estilo o la politica de respuesta desde la configuracion del sistema, sin exponer indicaciones en el texto y con una tasa de acierto diagonal del 97,2 %.
- Investigacion sobre adaptadores no estandar: sirve como referencia reproducible (semillas, checksums, registros) para estudiar LoRA disjunto, cabezas sigmoides calibradas y reinyeccion continua en modelos pequenos.
- Prototipado de bajo coste en hardware modesto: al mantener congelado un backbone de 0,5 B y entrenar solo 16,80 M de parametros, el adaptador se puede experimentar en GPU de consumo, aunque la latencia y el throughput concretos no estan documentados.

## Benchmarks y rendimiento

| Metrica | Resultado (seed 0) | 3 semillas | Referencia |
|---|---|---|---|
| Top-1 en seleccion de 16 herramientas no vistas | 92,6 % | 91,6 % ± 2,5 % | no disponible |
| AUROC NULL en prosa | 0,9888 | no disponible | no disponible |
| AUROC NULL con herramienta eliminada | 0,8539 | no disponible | no disponible |
| JSON valido | 95,0 % | no disponible | no disponible |
| Diferencia de orden de menu | 0,0 | no disponible | no disponible |
| Tasa diagonal de steering (6 modos) | 97,2 % | 95,8 % ± 1,8 % | no disponible |
| Tasa fuera de diagonal | 0,23 % | no disponible | no disponible |
| Control de causalidad maximo | 1,33 % | no disponible | no disponible |
| Tokens de prompt de menu | 0,0 | no disponible | 402,6 (P-LoRA) |
| Latencia media lote 1 (menus cacheados) | 73,8 ms | no disponible | 348,6 ms (P-LoRA) |
| Latencia de codificacion en frio (16 herramientas) | 136,4 ms | no disponible | no disponible |
| Bucle cerrado autonomo (M4) | 69,3 % | 66,3 % ± 3,2 % | 81,0 % (P-LoRA) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el backbone Qwen2.5-0.5B congelado y un adaptador de 64,1 MiB en FP32 sugieren un consumo bajo, pero no se publican mediciones.
- GPU recomendadas: no disponibles; por el tamano del backbone, cualquier GPU con al menos unos pocos GB de VRAM deberia poder cargarlo.
- GPU de consumo: probablemente compatible con RTX 3060, RTX 4060 o superiores, aunque no hay confirmacion en la informacion.
- Despliegue: no es compatible con `peft.PeftModel.from_pretrained()`; requiere el loader del repositorio `Techburst36/Decisions-Open-Menu-Models` y el script `experiments/12e_hardening/export_release_safetensors.py --unpack`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 73,8 ms de media en lote 1 con menus cacheados y 136,4 ms en codificacion en frio de 16 herramientas. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| OMM-12a (Qwen2.5-0.5B) | 16,80 M entrenables sobre 0,5 B congelado | no disponible | Tool calling por adaptador con steering silencioso | MIT |
| P-LoRA (referencia interna del informe) | no disponible | no disponible | LoRA con prompt de menu (402,6 tokens) | no disponible |
| Qwen2.5-0.5B base | 0,5 B | no disponible | LLM generalista | no disponible |

La comparativa se limita a la referencia interna P-LoRA del propio informe y al modelo base; no se dispone de datos de otros adaptadores de tool calling comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El bucle cerrado autonomo (M4) falla: 69,3 % en seed 0 y 66,3 % ± 3,2 % en tres semillas, por debajo del umbral pre-registrado del 75 % y del 81,0 % de P-LoRA. El fallo se atribuye a un desplazamiento de logits de -3,20 entre herramientas vistas y no vistas y a un desajuste entre steering con indicacion y neutral.
- Contaminacion de cache KV en multiturno: mantener R_in en la cache del turno 1 incrementa las salidas vacias de fin de secuencia en el turno 2 en +18,33 pp; se corrige evictando la posicion KV de R_in en los limites de turno.
- El autor reconoce siete problemas abiertos documentados en la seccion 7 del informe, con registros de fallo literales.
- Documentacion y buena parte de la implementacion fueron asistidas por IA; el propio autor advierte de que las conclusiones deben contrastarse con los registros crudos.
- No se especifican sesgos conocidos, composicion del dataset de entrenamiento ni cobertura idiomatica, por lo que no se puede evaluar el riesgo de sesgo ni el rendimiento fuera del ingles.
- Riesgo de alucinacion en la seleccion de herramientas: aunque la cabeza NULL filtra casos claros, el AUROC de 0,8539 con herramientas eliminadas indica margen de error.
- No es un sustituto directo de PEFT: la integracion requiere el loader propietario y no se documenta compatibilidad con stacks de inferencia estandar.
- La licencia MIT permite uso comercial, pero el estado experimental y las limitaciones anteriores desaconsejan su uso en produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Techburst36/omm-12a-qwen2.5-0.5b
- Repositorio del proyecto: https://github.com/Techburst36/Decisions-Open-Menu-Models
- Informe experimental: https://github.com/Techburst36/Decisions-Open-Menu-Models/blob/main/OMM_REPORT.md
- Seccion de limitaciones del informe: https://github.com/Techburst36/Decisions-Open-Menu-Models/blob/main/OMM_REPORT.md#7-limitations--open-problems
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
