# Wuzbak/tori

## Resumen

Tori es un experimento de arquitectura denominado "ring transformer", publicado por el usuario Wuzbak en Hugging Face. En lugar de apilar N bloques distintos, aplica un único bloque transformador repetidamente en anillo, rotando el flujo residual (residual stream) segun la fase de cada vuelta (lap) del ciclo toroidal. El problema que aborda es la eficiencia en profundidad: conseguir el comportamiento de un modelo profundo reutilizando parametros de un solo bloque.

Es relevante sobre todo como pieza de investigacion reproducible, no como modelo de produccion: el repositorio contiene implementacion (TypeScript y una reinsercion en Python) y verificacion, no pesos entrenados. La model card detalla los resultados de validacion del gradiente y pruebas de entrenamiento a anchuras muy pequenas (6 y 64) en ZeroGPU, con conclusiones que en parte refutan la propia hipotesis inicial del autor. No hay informacion sobre parametros, contexto, idiomas, cuantizacion ni datos de benchmark de tareas (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de anillo (ring transformer): un bloque aplicado repetidamente en anillo con rotacion del residual stream segun la fase de la vuelta; tipo "toroidal" segun las etiquetas del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Other / Defensive Public Commons |
| Formato de pesos | No aplica: el repositorio contiene codigo (TypeScript en `src/lib/tori/` y `base44/shared/tori*`; reimplementacion en Python bajo `twin/`), no pesos entrenados |

## Arquitectura y entrenamiento

Tori es un transformer con un unico bloque reutilizado N veces a lo largo de un ciclo circular; el residual stream se rota en cada lap segun la fase correspondiente. El autor ha escrito a mano tanto el forward pass como el backward pass, y el backward atraviesa todas las rotaciones hasta la primera vuelta. La verificacion se hizo contra diferencias finitas centrales: error relativo peor de 7.9e-09 con un lap y de 9.0e-09 con dos laps.

En entrenamiento se ejecuto en ZeroGPU con anchura 64, 1.500 pasos y 14,76 s de tiempo de GPU. La model card reporta evidencia de que la profundidad efectiva proviene de las laps: con anchura 6 se observo un 5 % con un lap frente a un 100 % con cuatro, y con anchura 64 un 18 % frente a un 100 %. El autor detecto en anchura 6 una caida al 42 % al superar la longitud entrenada, lo que le llevo a reescribir su contrato afirmando que las laps forman parte del contrato de entrenamiento; sin embargo, ese decaimiento no aparecio en anchura 64, donde cinco y seis laps mantuvieron el 100 %, por lo que el concepto de contrato estricto quedaria como artefacto de modelos pequenos. Ambas lecturas estan publicadas. No hay informacion sobre volumen de tokens, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto: no consta; el repositorio no distribuye pesos ni interfaz de inferencia para texto.
- Razonamiento, codigo y matematicas: no hay evaluacion publicada en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidad especial: el foco es la verificacion de gradientes y la reproducibilidad del bloque con rotacion toroidal. No se mencionan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion de arquitecturas profundas con parametros compartidos: como base para realizar ablaciones sobre numero de laps, anchura y rotacion del residual, ya que la implementacion reversada a mano permite gradientes exactos para comparar frente a transformers apilados.
- Validacion numerica de gradientes personalizados: el repositorio sirve para comprobar nuevos operadores con diferencias finitas centrales (el autor documenta errores relativos de ~8e-09) antes de integrarlos en librerias tipo PyTorch.
- Prototipado en TypeScript/JS bruto: la implementacion `src/lib/tori/` puede usarse como referencia para portar la idea a entornos web o Node.js en experimentos educativos.
- Reimplementacion en Python y sinergia con frameworks de entrada: la carpeta `twin/` sirve para senalar al implementador una referencia independiente al codigo original antes de integrar el bloque en un framework de entrenamiento.
- Docencia sobre decodificacion y reproducibilidad: la model card documenta explicitamente lo que no demuestra el experimento, util como caso de estudio sobre publicacion honesta de resultados negativos y refutaciones.
- Base para experimentacion en ZeroGPU/Hugging Face Spaces: el autor entreno en ZeroGPU con anchura 64 y 1.500 pasos (14,76 s), lo que la convierte en una referencia practica para reproducir con coste bajo el flujo de entrenamiento.
- Estudio de "ring attention" / conexiones residuales atipicas: la rotacion del residual stream por fase de lap es un mecanismo concreto con el que disenar comparativas frente a residual standard.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los unicos datos numericos publicados son verificacion de gradientes y saturacion de precision de laps:

| Metrica | Valor | Contexto |
|---|---|---|
| Error relativo peor vs. diferencias finitas (1 lap) | 7.9e-09 | Verificacion del backward pass |
| Error relativo peor vs. diferencias finitas (2 laps) | 9.0e-09 | Verificacion del backward pass |
| Precision con 1 lap / 4 laps (anchura 6) | 5 % / 100 % | Tarea: permutacion de tres pliegues fijos |
| Precision con 1 lap / 4 laps (anchura 64) | 18 % / 100 % | Igual tarea |
| Precision con 5 y 6 laps (anchura 64) | 100 % / 100 % | Sin decaimiento por encima de la longitud entrenada en esa anchura |
| Precision con 5 y 6 laps (anchura 6) | 42 % | Decaimiento por encima de la longitud entrenada en esa anchura |
| Tiempo de entrenamiento | 14,76 s de GPU, 1.500 pasos | ZeroGPU, anchura 64 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no hay pesos, y el autor no proporciona cifras de memoria.
- GPU recomendadas: no disponible. El entrenamiento documentado se ejecuto en ZeroGPU (Hugging Face Spaces) con anchura 64, lo que implica un modelo pequeno, pero no se detalla el modelo de GPU.
- Cabe en GPU consumer: no hay dato confirmado; la anchura 64 cabe previsiblemente en cualquier GPU consumer moderna, pero no se publica la medicion.
- Opciones de despliegue: no aplica, el repo no ofrece formato GGUF ni TensorRT-LLM/ONNX; unicamente codigo (TypeScript y Python) ejecutable para entrenar desde cero.
- Latencia y throughput estimados: no disponibles. La unica cifra temporal es el entrenamiento (14,76 s de GPU en 1.500 pasos a anchura 64), no comparable con inferencia.

## Comparativa con modelos similares

No disponible. No hay modelos publicados de "ring transformer" directamente comparables, y la model card no cita alternativas. Como referencia de categoria conceptual, el autor menciona solo el transformer convencional y la idea de "todo en una capa" tipica de Universal Transformer (no citado en la fuente), pero no hay cifras de comparativa publicadas. El lector debe tratar cualquier paralelismo como analogia conceptual, no como comparativa medida.

## Limitaciones y advertencias

- No hay pesos entrenados: el repositorio contiene la implementacion y las pruebas, no un modelo listo para usar. Esto invalida su uso inmediato en pipelines de inferencia (chat, codigo, etc.).
- La model card advierte de que una puntuacion perfecta en una permutacion de tres pliegues fija no implica comprension: la rotacion no tiene parametros aprendidos y esta fijada por el indice de lap.
- Las conclusiones sobre decaimientos al superar la longitud entrenada dependen de la anchura (artefacto en anchura 6; no replicado en anchura 64), por lo que las afirmaciones del autor sobre el "contrato" de entrenamiento cambiaron a lo largo del trabajo.
- El autor reconoce que la ruta GPU es una transcripcion de la ruta CPU y que su comprobacion de paridad no esta publicada; hasta su publicacion, las cifras de GPU deben considerarse no probadas frente a la referencia.
- Licencia Defensive Public Commons: no es una licencia permisiva al uso industrial; conviene revisar terminos antes de cualquier uso comercial o derivado, especialmente en produccion.
- No hay informacion sobre alucinacion, sesgos, idiomas, contexto ni cuantizaciones.
- La resena de validacion incluye el propio error numerico (~8e-09) como metrica, no medidas de calidad linguistica o de tarea; no hay pruebas de calidad de texto generado.

## Enlaces

- Hugging Face: https://huggingface.co/Wuzbak/tori
- El resto de enlaces (paper, blog, repositorio externo, demo) no aparecen en la informacion disponible; no consta que existan publicados.
