# Veritone/embedding-rotations

## Resumen

Veritone/embedding-rotations es un repositorio de artefactos estáticos publicado por Veritone que contiene matrices ortogonales fijas (rotaciones) para aplicar a vectores de embedding antes de su almacenamiento o cuantización en pipelines de búsqueda vectorial. No es un modelo de lenguaje ni un modelo de embedding entrenado: es un conjunto de constantes matemáticas versionadas, concretamente una matriz `rot1` de dimensión 768x768 en formato NumPy (`rot1/768.npy`), generada de forma determinista con una semilla fija.

El problema que resuelve es la cuantización escalar de embeddings cuyos valores están concentrados en pocas dimensiones: al multiplicar por una matriz ortogonal de Haar, la energía se reparte de forma uniforme por todas las dimensiones sin alterar productos escalares ni normas, lo que mejora la cuantización escalar y, por tanto, la eficiencia de almacenamiento y la velocidad de búsqueda vectorial exacta. Es relevante porque propone un contrato de inmutabilidad explícito (cada transformación tiene un nombre fijo, con su sha256 publicado) para evitar derivas de reproducibilidad en sistemas de recuperación en producción.

El repositorio tiene un tamaño de 0,0 GB (solo contiene el archivo `.npy`), cero descargas y cero likes en el momento de la consulta, y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (matriz ortogonal fija, no es un modelo neuronal) |
| Parametros totales | No disponible (matriz de 768x768 en float32, 589.824 valores) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No es un modelo cuantizado; su proposito es facilitar la cuantizacion escalar de embeddings a los que se aplica |
| Idiomas soportados | No disponible (independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | NumPy `.npy` (little-endian float32, `<f4`) |

## Arquitectura y entrenamiento

No existe arquitectura neuronal ni entrenamiento. El artefacto es una matriz ortogonal de dimensión 768x768 generada mediante descomposición QR de una matriz gaussiana estándar de 768x768 en float64, con semilla `numpy.random.default_rng(20261001)`, y posterior corrección de signos para obtener una distribución de Haar (Mezzadri, 2007). La matriz resultante se convierte a float32 little-endian y se publica como `rot1/768.npy`, con sha256 `947552c113aff0959091773bb89536d75e8a8746112e7cd1fe8f0db0a07ad4c5`.

La model card advierte explícitamente de que la matriz se generó una sola vez el 2026-10-01 con numpy 2.5.3 y que no debe regenerarse para "verificarla", porque la salida de QR no es bit-estable entre versiones de numpy y BLAS. El mecanismo de verificación es cargar el archivo y comprobar el sha256. La aplicación es directa: para un vector `v_rot = R @ v`, y para un lote de vectores en filas `V_rot = V @ R.T`. La normalización conmuta con la rotación, por lo que puede aplicarse antes o después. Se advierte de que no debe truncarse un vector rotado (no hay corte tipo Matryoshka), ya que la rotación mezcla todas las dimensiones y las primeras k componentes dejan de ser un embedding más pequeño.

## Capacidades

- Generacion de texto: no aplica.
- Razonamiento, codigo, matematicas: no aplica.
- Vision o audio: no aplica.
- Soporte de tool calling / function calling: no aplica.
- Soporte de agentes y multi-step reasoning: no aplica.
- Capacidades multilingues: no aplica.
- Capacidad especifica: transformacion ortogonal fija de embeddings de 768 dimensiones que preserva productos escalares y normas exactamente, redistribuye la energia entre dimensiones y puede mejorar la cuantizacion escalar de embeddings con concentracion de energia.
- Contrato de inmutabilidad: cada nombre de transformacion (`rot1`) identifica de forma permanente los bytes exactos de `rot1/768.npy`; cualquier matriz distinta recibe un nombre nuevo (`rot2`), nunca una revision del archivo existente.

## Casos de uso

- Cuantizacion escalar de embeddings en produccion: aplicar `rot1` a los embeddings de 768 dimensiones antes de cuantizarlos a int8 o int4 permite repartir la energia entre dimensiones y reducir el error de cuantizacion, manteniendo la búsqueda coseno exacta porque los productos escalares y las normas se conservan.
- Almacenamiento vectorial compacto: en bases de datos vectoriales con millones de vectores de 768 dimensiones, la rotacion previa a la cuantizacion escalar reduce el espacio en disco y memoria sin cambiar los resultados de recuperacion exacta.
- Versionado reproducible de pipelines de recuperacion: fijar una revision del repositorio y verificar el sha256 publicado permite garantizar que todos los entornos (desarrollo, staging, produccion) aplican exactamente la misma transformacion, evitando derivas por regenerar matrices con versiones distintas de numpy o BLAS.
- Migracion controlada de espacios de embedding: cuando se cambia de matriz, se introduce un nombre nuevo (`rot2`) en lugar de sobrescribir `rot1`, lo que permite mantener indices antiguos y nuevos en paralelo durante una migracion y comparar resultados.
- Integracion en pipelines de ingesta y consulta: la operacion `V @ R.T` para lotes es una multiplicacion matricial trivial que se puede insertar en el servicio de embeddings o en el indexador sin cambios en el modelo de embedding subyacente.
- Normalizacion y reescalado: como la normalizacion conmuta con la rotacion, un equipo puede normalizar antes o despues de rotar segun convenga a su arquitectura de servicio, sin alterar el resultado final.
- Experimentacion con tecnicas de cuantizacion: investigadores que comparan cuantizacion escalar sobre embeddings con distribuciones sesgadas pueden usar `rot1` como linea base reproducible frente a otras rotaciones o a la ausencia de rotacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo; la matriz ocupa 768 x 768 x 4 bytes = 2,25 MB en float32.
- GPU recomendadas: no disponible; la operacion es una multiplicacion matricial de 768x768 que puede ejecutarse en CPU sin problema.
- Cabe en cualquier consumer GPU y en CPU: el coste por vector es una multiplicacion de 768x768 (aproximadamente 1,2 millones de operaciones por vector).
- Opciones de despliegue: carga directa con NumPy (`numpy.load`), integracion en servicios de embedding propios, o inclusion en pipelines de indexado vectorial; no hay formato GGUF, safetensors ni soporte en vLLM, llama.cpp, Ollama o TGI porque no es un modelo generativo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada alternativas comparables de matrices ortogonales fijas publicadas para rotacion de embeddings.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de embedding: no genera texto, no codifica texto a vectores y no puede usarse como sustituto de un modelo de embedding.
- Solo cubre la dimension 768; no hay matrices publicadas para otras dimensiones en la informacion disponible.
- No admite truncado tipo Matryoshka: la rotacion mezcla todas las dimensiones, por lo que las primeras k componentes de un vector rotado no forman un embedding mas pequeno valido.
- La matriz no debe regenerarse para verificarla: la salida de QR no es bit-estable entre versiones de numpy y BLAS; la verificacion debe hacerse cargando el archivo y comprobando el sha256.
- La mejora en cuantizacion escalar es una expectativa razonada en la model card ("can help"), no una garantia medida con benchmarks publicados.
- El repositorio presenta cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de adopcion ni de validacion por terceros.
- Licencia Apache-2.0: permite uso comercial con atribucion y avisos de licencia, pero conviene revisar las obligaciones de notificacion en productos derivados.
- No se especifican idiomas ni sesgos porque el artefacto es independiente del dominio y del idioma.

## Enlaces

- Hugging Face: https://huggingface.co/Veritone/embedding-rotations
- Referencia citada en la model card: Mezzadri, F. (2007), "How to generate random matrices from the classical compact groups", https://arxiv.org/abs/math-ph/0609050
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
