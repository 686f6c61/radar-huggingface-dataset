# RainyBot/SeGo-pi-Phone

## Resumen

SeGo-pi-Phone es un checkpoint de politica robotica basado en PI0 (pi0), el modelo vision-language-action (VLA) de Physical Intelligence, afinado por el autor RainyBot para tareas especificas de manipulacion con telefono. Se distribuye como paquete de inferencia en PyTorch que incluye los pesos originales, las estadisticas de normalizacion, el tokenizer y la descripcion de la interfaz de inferencia. No es un checkpoint de Transformers (`AutoModel`), sino un checkpoint OpenPI que requiere el codigo compatible de RainyRobo/openpi para ejecutarse.

El modelo tiene 3.238.048.528 parametros (unos 3,2 mil millones) y un tamano de repositorio de 25,9 GB. Se trata de un checkpoint intermedio de la epoca 40 (paso de optimizador 66440) de un entrenamiento en curso de 60 epocas, por lo que el autor no reclama ningun resultado de evaluacion en bucle cerrado sobre un robot real. La relevancia actual es acotada: sirve como referencia de reproducibilidad para quien quiera inspeccionar o reanudar el afinamiento de PI0 sobre acciones de efector final en coordenadas absolutas.

La licencia es mixta: el codigo OpenPI es Apache-2.0, pero los componentes derivados de Gemma estan sujetos a los Gemma Terms of Use incluidos en el repositorio. El modelo solo declara soporte de ingles en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PI0 (vision-language-action, base pi0 de Physical Intelligence); no disponible el detalle interno de capas |
| Parametros totales | 3.238.048.528 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF declaradas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0-and-gemma-terms (codigo OpenPI Apache-2.0; componentes Gemma bajo Gemma Terms of Use) |
| Formato de pesos | safetensors (checkpoint PyTorch OpenPI) |

## Arquitectura y entrenamiento

SeGo-pi-Phone es un afinamiento de la politica PI0 base, un modelo vision-language-action que combina un backbone de lenguaje/vision con una cabeza de acciones para control robotico. La interfaz de inferencia recibe un diccionario `image` con tres vistas (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`), un vector de estado de 16 dimensiones y un `prompt` de tarea; las imagenes son arrays RGB uint8 en formato HWC. La salida son acciones de efector final en coordenadas absolutas: primero brazo izquierdo y luego derecho, cada uno con xyz, cuaternion xyzw y gripper.

Los datos de estado y accion tienen 16 dimensiones reales; el modelo opera con 32 dimensiones rellenadas (padding) y un horizonte de accion de 32 pasos. Para la interfaz con el robot deben conservarse las primeras 16 dimensiones de salida, ademas del sistema de coordenadas del dataset y la convencion de gripper. El checkpoint corresponde a la epoca 40 (paso 66440) de un entrenamiento de 60 epocas que sigue en curso. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones de control robotico de efector final (xyz, cuaternion y gripper) para ambos brazos a partir de imagenes y un prompt de tarea.
- Percepcion visual multi-camara: vista base mas muneca izquierda y derecha.
- Condicionamiento por instruccion en lenguaje natural (prompt de tarea) en ingles.
- Politica de horizonte de accion de 32 pasos con salida de 32 dimensiones (16 utiles).
- Inferencia en GPU con el codigo OpenPI de referencia.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Manipulacion con telefono en laboratorio: el modelo genera trayectorias de efector final para tareas de interaccion con un telefono, usando las tres vistas de camara y el prompt de tarea como condicionamiento.
- Reproduccion de experimentos de afinamiento PI0: al incluir pesos, estadisticas de normalizacion y tokenizer, permite reanudar o auditar el entrenamiento en la epoca 40 con el paso de optimizador 66440.
- Punto de partida para nuevos afinamientos: sirve como inicializacion para politicas de manipulacion bimanual en coordenadas absolutas, conservando la convencion de gripper del dataset original.
- Evaluacion de pipelines OpenPI: util para validar el despliegue con `scripts/serve_policy.py` y la configuracion `pi0_xtrainer2_phone_eef` antes de entrenar un checkpoint propio.
- Investigacion en VLA: permite estudiar el comportamiento de una politica PI0 afinada sobre acciones de 16 dimensiones con padding a 32 y horizonte de 32.
- Inferencia offline controlada: el tokenizer empaquetado permite reproducir la inferencia sin depender de la cache GCS estandar, util en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se reclama ningun resultado de evaluacion en bucle cerrado sobre robot real, y que la compatibilidad con GPU y robot real de este archivo no ha sido probada de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3,24 mil millones de parametros en precision completa (fp32) los pesos ocupan aproximadamente 13 GB, y en bf16/fp16 unos 6,5 GB, sin contar activaciones ni el resto del pipeline.
- GPU recomendadas: no disponible en la informacion; por tamano, una GPU de datacenter (A100, H100) es la opcion segura para precision completa, y una RTX 4090 (24 GB) podria alojar los pesos en bf16, aunque no hay confirmacion del autor.
- Cabe en GPU de consumo: probablemente en bf16 en GPUs de 16 GB o mas, pero no verificado; el autor no confirma compatibilidad.
- Opciones de despliegue: codigo OpenPI de RainyRobo/openpi mediante `scripts/serve_policy.py` con la configuracion `pi0_xtrainer2_phone_eef`; no se declaran soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeGo-pi-Phone | 3.238.048.528 | no disponible | VLA robotica (PI0 afinado) | apache-2.0-and-gemma-terms | Hugging Face (checkpoint OpenPI) |
| PI0 base (Physical Intelligence) | no disponible en la informacion | no disponible | VLA robotica generalista | no disponible en la informacion | no disponible en la informacion |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de SeGo-pi-Phone ni de alternativas en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa.

## Limitaciones y advertencias

- Checkpoint intermedio (epoca 40 de 60) de un entrenamiento en curso: no representa el modelo final ni ha sido validado en bucle cerrado sobre robot real.
- El autor no ha probado de forma independiente la inferencia en GPU ni la compatibilidad con robot real de este archivo.
- Solo declara soporte de ingles; el prompt de tarea debe formularse en ese idioma.
- Requiere conservar el sistema de coordenadas del dataset y la convencion de gripper; alterarlos invalida las acciones generadas.
- La salida tiene 32 dimensiones pero solo las 16 primeras son utiles para la interfaz del robot; usar las dimensiones de padding produce acciones incorrectas.
- Licencia mixta: el uso comercial debe respetar tanto Apache-2.0 como los Gemma Terms of Use; los componentes derivados de Gemma imponen restricciones adicionales.
- No es un checkpoint de Transformers: no puede cargarse con `AutoModel` ni con herramientas estandar de inferencia de texto.
- El tokenizer empaquetado debe colocarse manualmente en la cache GCS para inferencia totalmente offline.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado en la informacion disponible; al ser una politica de acciones, el fallo se manifiesta como trayectorias erroneas mas que como texto.
- Sin datos publicados de benchmarks, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/RainyBot/SeGo-pi-Phone
- Licencia Gemma: https://huggingface.co/RainyBot/SeGo-pi-Phone/blob/main/LICENSE_GEMMA.txt
- Repositorio de codigo compatible: RainyRobo/openpi (referenciado en la model card; no se proporciona URL completa en la informacion disponible)
