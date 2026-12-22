# zzzmahesh/Qwen3-0.6B-WSP-Python-Repair-v4

## Resumen

Qwen3-0.6B-WSP-Python-Repair-v4 es un checkpoint experimental derivado de Qwen/Qwen3-0.6B mediante una edicion de pesos (weight-space programming) orientada a la reparacion de expresiones Python de una sola linea. Lo publica el usuario zzzmahesh en Hugging Face y se distribuye con licencia Apache 2.0 en precision BF16 completa (751.632.384 parametros, repositorio de 1,5 GB). No es un fine-tuning clasico: la modificacion se aplica directamente sobre la matriz `model.layers.27.mlp.down_proj.weight` del modelo base, sin gradientes.

El modelo resuelve un problema muy acotado: dado un fragmento de codigo con un fallo (expresion, firma de funcion y ejemplo que falla), generar la expresion corregida. El autor reporta mejoras descriptivas frente al base original en 48 tareas sinteticas (26/48 frente a 20/48 en modo agente con lectura, parcheo, ejecucion de tests y reintento), aunque el propio autor advierte que el resultado a nivel de issue es estadisticamente no concluyente al 5 % (p = 0,10938).

Su relevancia es metodologica mas que de rendimiento: documenta de forma reproducible un flujo de edicion de pesos con auditoria de hashes, banco de evidencias parcheado y scripts de rescoring, util para investigadores interesados en model editing de bajo coste sobre modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), edicion puntual en `model.layers.27.mlp.down_proj.weight` |
| Parametros totales | 751.632.384 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-0.6B; no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-0.6B (revision `c1899de289a04d12100db370d81485cdf75e47ca`) y mantiene intacta la arquitectura del modelo base, salvo una modificacion supervisada y sin gradientes en la matriz de proyeccion descendente del MLP de la capa 27. La matriz se ajusta con una regularizacion ridge (0,04) para maximizar el margen entre tokens objetivo y tokens competidores, con margen solicitado de 9,0, penalizacion de oponente 0,0 y aumento de datos activado. El cambio relativo redondeado de la matriz es del 14,001 % y las posiciones de lectura tuvieron cambio solicitado nulo durante el ajuste.

El proceso de estudio uso 32 problemas de soporte, 16 de desarrollo y 48 issues reservados, con cuatro renombrados sistematicos de soporte. Se realizo una auditoria de bytes final que restauro el hash del shard original. Las muestras se generaron con Transformers 5.22.2 y PyTorch 2.15.0 en CPU sobre Linux, con decodificacion greedy y un canal nativo de razonamiento acotado a 32 tokens antes de la primera edicion (etiquetas think). El autor advierte que los resultados pueden variar con el batching, la implementacion y el dtype.

## Capacidades

- Generacion de texto y completado de codigo en el dominio especifico de reparacion de expresiones Python de una linea.
- Edicion de expresiones a partir de un contexto que incluye comentario, expresion buggy y cabecera de funcion hasta `return`.
- Modo agente controlado por un controlador externo: solicitud de lectura de fichero, ejecucion de herramienta de reparacion y un reintento opcional sin razonamiento.
- Razonamiento breve en un canal nativo limitado a 32 tokens (etiquetas think).
- Soporte de tool calling: no documentado de forma autonoma; el controlador externo emite las llamadas, no el modelo.
- Capacidades multilingues: no disponibles; el foco es Python en ingles.
- Capacidades especiales: ninguna adicional documentada (sin vision, audio ni planificacion autonoma).

## Casos de uso

- Reparacion automatizada de expresiones en pipelines de CI: el modelo puede recibir la expresion fallida y la firma de la funcion y devolver una sustitucion candidata que luego se valida ejecutando la suite de tests.
- Asistente de depuracion en notebooks: dada una celda con una expresion incorrecta y un ejemplo que falla, el modelo propone una correccion de una linea que el usuario revisa antes de aplicar.
- Generacion de parches en herramientas tipo linter: integrado como generador de candidatos en un bucle de lectura-parcheo-test-reintento, con el controlador encargado de abrir el fichero y ejecutar el test.
- Investigacion en model editing: sirve como caso reproducible para evaluar tecnicas de edicion de pesos sin gradientes, con evidencias, hashes y scripts de rescoring incluidos en el repositorio.
- Evaluacion comparativa de checkpoints editados: el archivo `comparison.json` y `evidence.zip` permiten reproducir las metricas y comparar contra el base original bajo presupuestos identicos.
- Prototipado educativo de agentes minimos: el ejemplo del controlador (lectura de fichero, invocacion de herramienta, reintento sin razonamiento) sirve como plantilla para ensenar bucles de agente con presupuesto de tokens acotado.
- Filtrado de candidatos en tareas de sintesis de codigo: como generador de bajo coste en CPU para proponer expresiones que luego se verifican con tests visibles y entradas retenidas.

## Benchmarks y rendimiento

Datos reportados por el autor sobre 48 issues sinteticos (16 de ellos requieren combinaciones o condiciones alteradas). Cada solve exige pasar 4 tests visibles y 80 entradas retenidas con tipos de salida exactos.

| Tarea Python | Base original | Export editado | Ganado / perdido |
|---|---:|---:|---:|
| Leer, parchear, ejecutar tests y reintentar | 20/48 | 26/48 | 8 / 2 |
| Solo primer parche | 13/48 | 16/48 | 6 / 3 |
| Ultimas 16 operaciones combinadas, tras reintento | 2/16 | 4/16 | 2 / 0 |
| Completado directo sin herramientas | 26/48 | 27/48 | 8 / 7 |

Significacion estadistica reportada: probabilidad bilateral emparejada por issue de 0,10938 para el editor y 1 para completado directo; agrupando las 48 tareas en 11 familias predefinidas, 0,03125 y 1 respectivamente. El autor califica el resultado a nivel de issue como no concluyente al 5 % y senala que el agente editado no resolvio mas tareas que el completado directo con los mismos pesos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en BF16 para pesos (751,6 M de parametros); el pico real depende del contexto y del runtime.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; el autor genero las muestras en CPU sobre Linux, por lo que la inferencia en CPU es viable para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; tambien en Apple Silicon y en CPU.
- Opciones de despliegue: Transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del Hub. No se documentan recetas para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El autor solo indica decodificacion greedy en CPU y un tope de 28 tokens por expresion y 32 tokens de razonamiento previo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3-0.6B-WSP-Python-Repair-v4 | 751,6 M | No disponible | Edicion de pesos para reparacion Python | Apache 2.0 | Hugging Face (9 descargas) |
| Qwen/Qwen3-0.6B (base) | 751,6 M | No disponible en esta ficha | Modelo generalista de texto y codigo | Apache 2.0 | Hugging Face |
| Modelos de reparacion de codigo especializados | No disponible | No disponible | Fine-tuning supervisado sobre tareas de bug fixing | Variable | No disponible |

La comparativa directa con el base original es la mas informativa: mismo tamano, misma arquitectura y misma licencia, con diferencias acotadas al dominio de reparacion de expresiones. No se dispone de datos de benchmarks frente a otros modelos de reparacion de codigo.

## Limitaciones y advertencias

- El propio autor califica los resultados como exploratorios y especificos de la tarea; el resultado a nivel de issue no alcanza significacion al 5 %.
- Las 48 issues son sinteticas y comparten patrones de diseno con el entrenamiento; el modelo pudo haber visto patrones similares en el preentrenamiento.
- El modo agente no supero al completado directo con los mismos pesos, por lo que no hay evidencia de planificacion autonoma de herramientas.
- El modelo no esta validado para trabajo general de repositorios, soporte xhigh ni cuestiones de seguridad.
- Riesgo de alucinacion en expresiones fuera del dominio de una linea; las expresiones generadas deben tratarse como no confiables y ejecutarse en entorno aislado (el autor recomienda libseccomp y un Linux desechable).
- Los resultados pueden variar con batching, implementacion y dtype; se recomienda cargar en la precision original y en modo evaluacion.
- No se documentan sesgos conocidos ni cobertura multilingue; el foco es Python en ingles.
- Licencia Apache 2.0 permite uso comercial, pero la modificacion es independiente y no implica aval de los autores originales de Qwen.
- Se recomienda conservar el checkpoint original para rollback.

## Enlaces

- Hugging Face: https://huggingface.co/zzzmahesh/Qwen3-0.6B-WSP-Python-Repair-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Evidencias emparejadas: `evidence.zip` (en el repositorio del modelo)
- Estadisticas comparativas: `comparison.json` (en el repositorio del modelo)
- Documentacion de cambios y checksums: `wsp.json` (en el repositorio del modelo)
- Licencia: `LICENSE` (Apache 2.0, en el repositorio del modelo)
