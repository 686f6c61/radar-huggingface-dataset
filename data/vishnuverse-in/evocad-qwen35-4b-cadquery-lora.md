# vishnuverse-in/evocad-qwen35-4b-cadquery-lora

## Resumen

Evo CAD es un adaptador LoRA de bajo rango (rank 32, alpha 64) desarrollado por vishnuverse-in sobre el modelo base Qwen/Qwen3.5-4B. Su proposito es generar programas de CadQuery 2.7 (Python) que describen piezas mecanicas simples, incluyendo una dimension con nombre que el usuario puede editar y reconstruir. El adaptador tiene un tamano de repositorio de 0,3 GB y se distribuye en dos formatos: un adaptador MLX para Apple Silicon y un adaptador PEFT estandar.

El modelo resuelve un problema concreto de diseno asistido por ordenador: traducir descripciones textuales de piezas mecanicas a codigo CAD editable. Es relevante como ejemplo de especializacion de un modelo pequeno (4B) mediante LoRA para una tarea vertical muy acotada, con resultados medidos sobre conjuntos de prueba propios.

La licencia del adaptador es Apache 2.0. El modelo esta pensado para investigacion y para generar borradores de codigo CadQuery que deben verificarse geometricamente antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64, dropout 0) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base Qwen3.5-4B); adaptador LoRA sobre modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador MLX y PEFT; cuantizacion del base no especificada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (mlx/adapters.safetensors y adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA sobre Qwen/Qwen3.5-4B (revision 851bf6e8 en las pruebas del autor) usando la plataforma Adaption AutoScientist en modo Instruction Tuning "Tiny". Se aplica sobre los modulos de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) con rank 32, alpha 64 y dropout 0. El entrenamiento realiza 10 pasadas sobre los datos (220 pasos), con learning rate 0.00005, schedule coseno, warmup 0.05 y weight decay 0.01.

El conjunto de datos tiene 1.265 filas: 1.080 filas propias generadas a partir de plantillas para 9 disenos de piezas (todas las construcciones pasaron las comprobaciones) y 185 filas adaptadas del dataset CadQuery-Bauteilbeschreibungen-DE (CC BY 4.0), traducidas y verificadas. Un modelo de IA reviso 30 filas adaptadas; ninguna persona reviso esas filas. El analisis de cadenas de codigo muestra que el entrenamiento no incluye programas con counterbore, countersink ni chamfer.

La generacion se realiza con decodificacion greedy y con el modo de razonamiento desactivado (etiquetas think desactivadas en generate.py). El script anade un texto de peticion fijo.

## Capacidades

- Generacion de codigo CadQuery 2.7 en Python a partir de descripciones textuales de piezas mecanicas.
- Declaracion de una dimension con nombre editable para reconstruir la pieza con otro valor.
- Generacion de texto y codigo general heredada del modelo base Qwen3.5-4B.
- Capacidad de razonamiento del modelo base (modo think desactivado en la inferencia del adaptador).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (en).
- Capacidades especiales: generacion de codigo CAD con dimension editable; sin vision ni audio.

## Casos de uso

- Borrador de codigo CadQuery para piezas simples: el modelo genera un programa Python con una dimension con nombre a partir de una descripcion con tamanos, posiciones, direcciones y origen; el ingeniero revisa y ajusta el codigo antes de construir.
- Edicion parametrica rapida: dado un programa generado, el usuario cambia el valor de la dimension nombrada y reconstruye la pieza sin reescribir el codigo.
- Investigacion en text-to-CAD con modelos pequenos: el adaptador sirve como referencia para estudiar la especializacion de modelos de 4B mediante LoRA en tareas de generacion de codigo CAD.
- Prototipado de plantillas de entrenamiento: los resultados por conjunto de pruebas (10/10 en tamanos nuevos de disenos entrenados) permiten evaluar la calidad de plantillas y datos sinteticos.
- Generacion de codigo en entornos aislados: el modelo produce codigo Python que puede ejecutarse en sandbox sin red para validar geometria con comprobaciones automaticas.
- Evaluacion comparativa de metodos de prompting: el autor compara el adaptador con el modelo base usando el mismo texto de peticion, software, precision y ajustes, lo que permite reproducir la comparacion en nuevos disenos.
- Primer borrador en pipelines de diseno mecanico: integrable como paso inicial de generacion de codigo CAD, siempre con verificacion geometrica posterior por persona o programa.

## Benchmarks y rendimiento

Un caso pasa solo si la primera pieza y dos ediciones de dimension superan las comprobaciones geometricas. Cada caso tiene una unica respuesta, sin reintento ni reparacion.

| Conjunto de prueba | Casos | Modelo base | Evo CAD |
|---|---:|---:|---:|
| Benchmark: tamanos nuevos de disenos entrenados | 10 | 0 | 10 |
| Variant set: disenos no presentes en entrenamiento | 10 | 0 | 1 |
| Development set (usado para seleccionar el modelo) | 30 | 0 | 20 |

Notas del autor: los conjuntos de prueba son pequenos y el mismo autor escribio las plantillas de entrenamiento y los conjuntos de prueba. Muchas respuestas del modelo base se detuvieron en el limite de longitud y el resto tenia codigo que no se ejecutaba. En una prueba anterior con otra configuracion, el modelo base relleno un formato JSON fijo y paso 8 de 10 casos de benchmark y 4 de 10 de variant; no es una comparacion directa. No se comparo con modelos CAD especializados.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta un pico de memoria MLX de 9,22 GB en Apple M3 Pro con el adaptador MLX.
- GPU recomendadas: no disponible en la informacion proporcionada; las pruebas se hicieron en Apple Silicon (M3 Pro).
- Cabe en GPU consumer: no disponible; en Apple M3 Pro el pico es de 9,22 GB.
- Opciones de despliegue: MLX (mlx 0.32.5, mlx-lm 0.32.2) con generate.py; PEFT no fue probado por el autor.
- Latencia y throughput estimados: mediana de 9 a 11 segundos por respuesta en Apple M3 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en text-to-CAD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evo CAD (Qwen3.5-4B + LoRA) | 4B base + adaptador LoRA | no disponible | 10/10 benchmark, 1/10 variant, 20/30 dev | Apache 2.0 | Hugging Face (adaptador) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 0/10 benchmark, 0/10 variant, 0/30 dev | no disponible en la informacion | Hugging Face |
| Modelos CAD especializados | no disponible | no disponible | no comparado por el autor | no disponible | no disponible |

El autor indica explicitamente que no comparo este modelo con modelos CAD especializados.

## Limitaciones y advertencias

- El modelo funciona para los disenos de piezas presentes en sus datos de entrenamiento; no es fiable para disenos nuevos (1/10 en el variant set).
- Fallo en todos los casos de desarrollo de 4 disenos: bloque con escalon en un extremo, soporte con dos agujeros, brida con cubo elevado y eje con collar central.
- Solo ingles y milimetros.
- No usar en produccion, piezas de seguridad ni piezas estructurales.
- La salida es codigo Python: ejecutarlo solo en entorno aislado y sin acceso a red.
- El entrenamiento no incluye programas con counterbore, countersink ni chamfer.
- No se revisaron manualmente las 185 filas adaptadas; solo un modelo de IA examino 30 de ellas.
- Los conjuntos de prueba son pequenos y el mismo autor escribio las plantillas y los conjuntos de prueba.
- El adaptador PEFT (adapter_model.safetensors) no fue probado con PyTorch/PEFT; todos los resultados usan el adaptador MLX.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia para uso comercial: el adaptador y el codigo son Apache 2.0; la licencia del modelo base no se detalla en la informacion proporcionada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/vishnuverse-in/evocad-qwen35-4b-cadquery-lora
- Dataset: https://huggingface.co/datasets/vishnuverse-in/evocad-text-to-cadquery
- Codigo y comprobaciones: https://github.com/vishnuverse/evocad
- Dataset adaptado: https://huggingface.co/datasets/mc9901708/CadQuery-Bauteilbeschreibungen-DE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento: https://adaptionlabs.ai
- Visualizacion de datos: https://adaptionlabs.ai/app/chat/visualize/bb330a68-5e84-4b28-87f6-4f1b1ecb924f
