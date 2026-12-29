# therefineryjsy/NemoChonk-Flash-422B-A24B-Decode-Codes-4x-DGX-Spark

## Resumen

NemoChonk-Flash-422B-A24B-Decode-Codes-4x-DGX-Spark no es un modelo completo, sino un conjunto de codigos de decodificacion cuantizados en GPTQ (4 y 5 bits) de las capas densas de mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo MoE de 422.000 millones de parametros totales y 24.000 millones activos. Lo publica el usuario therefineryjsy para su uso con el motor nemochonk-flash-4x-dgx-spark, disenado para ejecutar el modelo sobre cuatro DGX Spark en paralelo mediante tensor parallelism.

El paquete contiene cuatro ficheros safetensors, uno por cada DGX Spark (rank 0 a 3), de 3,9 GB cada uno, con codigos uint8, escalas en BF16 y puntos cero asimetricos por cada 64 pesos. Las capas de mezcla de expertos no se incluyen: permanecen con los pesos originales de Mistral. El motor usa estos codigos durante la escritura (decode) en pasos de hasta 48 tokens y lee los prompts con sus pesos de 8 bits.

Su relevancia es practica: permite reducir el coste de memoria y mejorar el rendimiento de decodificacion en despliegues multi-nodo con DGX Spark, pasando de 71-73 tokens por segundo con un usuario a 80-81 tokens por segundo con estos codigos, con un aumento de perplejidad de solo +0,30 % en la ruta de decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de NemoChonk-Flash-422B-A24B-Preview (transformer con proyecciones de atencion lineal en 40 capas) |
| Parametros totales | 422.000 millones (modelo base) |
| Parametros activos | 24.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits (40 capas de proyeccion de entrada de atencion lineal) y 5 bits (236 capas); escalas BF16, puntos cero uint8, agrupacion de 64 pesos |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (4 ficheros, uno por rank, 3,9 GB cada uno; codigos uint8, escalas BF16, puntos cero uint8) |

## Arquitectura y entrenamiento

Este repositorio no entrena un modelo nuevo: contiene codigos de decodificacion GPTQ generados a partir de los pesos BF16 originales de NemoChonk-Flash-422B-A24B-Preview. El proceso cubre 276 capas: 40 a 4 bits (las proyecciones de entrada de atencion lineal) y 236 a 5 bits. La cuantizacion GPTQ se realizo con 8.192 filas de entrada registradas por capa y un factor de amortiguamiento de 0,1, con una escala y un punto cero asimetricos por cada 64 pesos; las escalas se fijaron en BF16 antes de ejecutar GPTQ. Las capas divididas por entrada se corrigieron como matrices completas antes de dividirlas.

El formato de cada capa `L` incluye `L.q` (codigos uint8), `L.s` (escalas BF16), `L.z` (puntos cero uint8) y `L.sum` (primera y ultima fila del original, para verificar la coincidencia al cargar). El peso se reconstruye como `(q - z) * s`. El script `gptq_export.py` del repositorio de GitHub genero estos ficheros; las entradas registradas por capa no se incluyen en el repositorio. La arquitectura subyacente es un transformer MoE con atencion lineal en parte de las capas, segun se deduce de la descripcion de las 40 capas a 4 bits.

## Capacidades

- Generacion de texto autoregresiva en el motor nemochonk-flash-4x-dgx-spark, con decodificacion en pasos de hasta 48 tokens.
- Lectura de prompts con pesos de 8 bits del motor; los codigos GPTQ se usan solo en la fase de escritura.
- Soporte de tool calling: la model card indica que no hubo llamadas a herramientas malformadas en el conjunto de prueba.
- Razonamiento y generacion de codigo: se superaron 120 de 120 tareas de programacion en el conjunto de prueba.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Despliegue de inferencia MoE de gran escala en cuatro DGX Spark: el paquete esta dividido por rank para tensor parallelism sobre cuatro nodos, con un fichero de 3,9 GB por nodo, lo que simplifica la distribucion y reduce el espacio en disco frente a los pesos completos.
- Servicio de chat multi-usuario con baja latencia: con 16 usuarios concurrentes el motor alcanza 282-295 tokens por segundo frente a 281-285 con los pesos de 6 bits por defecto, manteniendo el aumento de perplejidad por debajo del 0,3 % en decodificacion.
- Generacion de codigo en produccion: el modelo supero 120 de 120 tareas de programacion en las pruebas del autor, por lo que es adecuado para tareas de autocompletado y generacion de codigo en pipelines internos.
- Agentes con tool calling: la ausencia de llamadas malformadas en el conjunto de prueba lo hace apto para flujos de agentes que invocan funciones externas.
- Evaluacion comparativa de tecnicas de cuantizacion: los ficheros permiten comparar directamente GPTQ 4/5 bits frente a las copias de 6 bits generadas por el motor, con metricas de perplejidad y throughput documentadas.
- Investigacion sobre decodificacion especulativa y codigos enteros: el formato `(q - z) * s` con verificacion de primera y ultima fila sirve como referencia reproducible para estudiar el impacto de la cuantizacion en la ruta de decode.
- Optimizacion de memoria en nodos con VRAM limitada: al mantener los pesos MoE originales y cuantizar solo las capas densas, se reduce la huella de memoria sin tocar los expertos, lo que facilita ajustar el despliegue a la memoria disponible por Spark.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (imagen `s19`, cuatro DGX Spark por switch de 200G, sin limite de reloj de GPU, medidos el mismo dia tras reinicio):

| Configuracion | 1 usuario (tok/s) | 4 usuarios (tok/s) | 16 usuarios (tok/s) | Cambio de perplejidad lectura / escritura |
|---|---|---|---|---|
| Copias de 6 bits por defecto | 71 a 73 | 152 a 157 | 281 a 285 | +0,55 % / +0,26 % |
| Estos codigos GPTQ | 80 a 81 | 158 a 168 | 282 a 295 | +0,55 % / +0,30 % |

- Velocidad de lectura: aproximadamente 3.000 tokens por segundo con un prompt de 46K.
- Perplejidad frente a los pesos originales de Mistral en la configuracion `s19` completa: +0,55 % en prefill, +0,30 % en decode y +0,33 % con ocho peticiones simultaneas, con intervalos de confianza del 95 % dentro de +1 %.
- Calidad funcional: 0 llamadas a herramientas malformadas y 120 de 120 tareas de programacion superadas en el conjunto de prueba.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; cada fichero de codigos ocupa 3,9 GB y se carga en un DGX Spark distinto en configuracion de cuatro nodos.
- GPU recomendadas: cuatro NVIDIA DGX Spark interconectados mediante un switch de 200G, con tensor parallelism sobre cuatro ranks.
- GPU de consumo: no disponible; el despliegue documentado esta pensado para DGX Spark.
- Opciones de despliegue: motor nemochonk-flash-4x-dgx-spark (imagen `s19` recomendada, `s11` o posterior compatible), con vLLM y GPTQ como tecnologias de soporte segun las etiquetas del repositorio. El motor tambien puede generar copias de 6 bits si no se proporcionan estos codigos.
- Latencia y throughput: 80-81 tok/s con un usuario, 158-168 tok/s con cuatro y 282-295 tok/s con dieciseis; lectura de aproximadamente 3.000 tok/s en prompts de 46K.
- Verificacion al arranque: el motor compara la primera y ultima fila de cada capa con los pesos originales y detiene la carga si no coinciden.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | no disponible | Referencia de perplejidad | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Copias de 6 bits generadas por el motor | 422B totales / 24B activos | no disponible | 71-73 tok/s (1 usuario), +0,26 % perplejidad en decode | mistral-5-ecosystem-open-weight-license | Generadas en tiempo de arranque por el motor |
| Este repositorio (codigos GPTQ 4/5 bits) | 422B totales / 24B activos | no disponible | 80-81 tok/s (1 usuario), +0,30 % perplejidad en decode | mistral-5-ecosystem-open-weight-license | Hugging Face (therefineryjsy) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: requiere los pesos originales de mistralai/NemoChonk-Flash-422B-A24B-Preview y el motor nemochonk-flash-4x-dgx-spark para funcionar.
- Las capas MoE no estan incluidas; solo se cuantizan las capas densas.
- El despliegue documentado esta restringido a cuatro DGX Spark con tensor parallelism por rank; no hay datos de funcionamiento en otras configuraciones de hardware.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el aumento de perplejidad de hasta +0,55 % en prefill indica una degradacion pequena pero medible frente a los pesos originales.
- Idiomas soportados: no disponible.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License incluye condiciones para negocios de modelo como servicio y para empresas con ingresos superiores a 1.000 millones de dolares. El modelo no esta hecho ni respaldado por Mistral; se requiere atribucion (2026 - Mistral).
- Las entradas registradas por capa usadas para GPTQ no se distribuyen, por lo que la reproducibilidad exacta de la cuantizacion no esta garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/therefineryjsy/NemoChonk-Flash-422B-A24B-Decode-Codes-4x-DGX-Spark
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor de inferencia: https://github.com/getrefined/nemochonk-flash-4x-dgx-spark
- Licencia: LICENSE.md en el repositorio de Hugging Face
