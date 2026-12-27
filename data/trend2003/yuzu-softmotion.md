# trend2003/yuzu-softmotion

## Resumen

Yuzu SoftMotion 2 es un modelo neuronal compacto desarrollado por el usuario trend2003 para la síntesis de movimiento secundario en mallas 3D de cuerpos con prenda ajustada. Dado un movimiento de entrada, una postura, apoyos y una forma corporal parametrizada, el modelo predice 81 desplazamientos 3D locales por lado (offset por vértice de la superficie) que simulan el comportamiento de un cuerpo blando con física aproximada. Se presenta como un reemplazo aprendido de un simulador de cuerpo blando (synthetic teacher) que opera a 60 Hz y se ejecuta íntegramente en navegador mediante Three.js y WebGL.

El modelo es extremadamente pequeño (189.952 parámetros según los metadatos del Hub; 763,2 kB de pesos) y está diseñado para inferencia en tiempo real con un paso de simulación fijo de 60 Hz. Incluye controles continuos de forma (seis por lado: proyección, anchura base, altura base, caída, volumen superior y separación), soporte de posturas asimétricas, cargas locales sobre la prenda y una herramienta en Python para transferir los offsets a mallas con cualquier número de vértices.

Su relevancia actual reside en que demuestra que un modelo de ~190K parámetros puede aproximar un simulador de cuerpo blando físicamente informado con un error RMSE inferior a 1 mm en la mayoría de los conjuntos de prueba, permitiendo animación de personajes con física de tela y cuerpo en el navegador sin GPU de servidor. Es un experimento independiente de Mercury Yuzu 3D Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con convolución temporal (temporal-convolution), inferida de los tags y de la descripción del modelo |
| Parametros totales | 189.952 (metadatos del Hub); 763,2 kB de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de secuencia temporal a 60 Hz, sin ventana de contexto lingüístico) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el tamaño de 763,2 kB sugiere precisión baja o float32/float16 compacta, pero no se especifica) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La arquitectura emplea convolución temporal para procesar secuencias de movimiento a 60 Hz. El modelo recibe como entrada controles de forma (seis por lado), transformaciones de animación, información de postura (flexión hacia delante, inclinación lateral, torsión axial, elevación independiente de hombros y compresión del brazo), contactos, soportes y propiedades de material, y produce 81 offsets 3D locales por lado sobre la superficie de la malla. El maestro sintético que genera los datos de entrenamiento es un simulador con cuatro capas de rejilla de 11 × 11 nodos, borde fijo, elasticidad no lineal, amortiguación, penalización de divergencia y cargas de hombro distribuidas, integrado con cuatro subpasos por fotograma de 60 Hz.

El entrenamiento se realiza mediante supervisión contra ese simulador (no se menciona RLHF ni DPO, al no ser un modelo de lenguaje). La innovación principal es el condicionamiento explícito en la forma corporal: el modelo aprende cómo cambia el movimiento secundario según la forma, la postura y el soporte de la prenda. Los informes de evaluación incluyen 64 combinaciones de formas y movimientos no vistos, con 16 clips por celda, y se publican los registros de entrenamiento, dataset y evaluación en el repositorio.

## Capacidades

- Síntesis de movimiento secundario de cuerpo blando sobre mallas 3D con prenda ajustada.
- Predicción de 81 offsets 3D locales por lado (162 en total) sobre la superficie.
- Condicionamiento continuo en forma corporal: seis controles por lado (proyección, anchura base, altura base, caída, volumen superior y espaciamiento).
- Soporte de posturas asimétricas, inclinación, torsión, elevación de hombros, compresión de brazo, posturas supinas y laterales.
- Simulación a paso fijo de 60 Hz apta para tiempo real en navegador (Three.js/WebGL).
- Aplicación de cargas locales sobre la prenda mediante arrastre interactivo.
- Transferencia a mallas arbitrarias: helper en Python que estima los controles de forma a partir de la superficie y mapea los offsets a cualquier número de vértices.
- Integración con rigs de animación mediante guía de integración (RIG.md).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Animación de personajes en navegador: el modelo ejecuta la simulación a 60 Hz con 763,2 kB de pesos, lo que permite animar personas con prenda ajustada en una página web sin servidor de física dedicado.
- Prototipado interactivo de avatares: el diseñador cambia la forma corporal (ocho perfiles predefinidos más un par asimétrico) y reproduce los mismos tres segundos de movimiento para comparar cómo responde la prenda.
- Previsualización de ropa deportiva en e-commerce: se aplica la carga local sobre la prenda arrastrando y se observa el desplazamiento en milímetros, útil para validar el ajuste antes de fabricar.
- Integración en pipelines de animación 3D: el helper de Python transfiere los offsets a mallas de distinto recuento de vértices, permitiendo incorporar el movimiento secundario a personajes ya existentes en Blender u otro software.
- Generación de datos sintéticos de cuerpo blando: el modelo aproxima un simulador físico con un coste computacional mínimo, útil para poblar datasets de animación o entrenar otros modelos de movimiento.
- Educación e investigación en física de cuerpos blandos: la comparativa de 64 celdas y las trazas interactivas permiten estudiar el efecto de la forma y la postura sobre el equilibrio y la respuesta dinámica.
- Evaluación de rigs: la guía RIG.md y la transferencia de offsets facilitan comprobar cómo se comporta un rig ante posturas extremas (alcance asimétrico, aterrizaje, liberación súbita).

## Benchmarks y rendimiento

El autor publica el error RMSE en milímetros (vector 3D) frente al simulador maestro, promediado sobre todos los fotogramas y los 81 puntos libres de la superficie. La columna «forma fija» ejecuta los mismos pesos v2 con las seis entradas de forma a cero.

| Conjunto de movimiento | Clips | v2 | v2 con forma fija | v1 |
|---|---:|---:|---:|---:|
| Test estándar | 1.024 | 0,582 | 4,131 | 5,784 |
| Movimiento, postura y contacto (subconjunto) | 138 | 0,841 | 4,791 | 7,222 |
| Formas y movimientos no vistos | 1.024 | 0,292 | 3,532 | 5,069 |
| Flexión hacia delante | 128 | 0,093 | 4,950 | 5,269 |
| Supino | 128 | 0,152 | 4,259 | 5,686 |
| Decúbito lateral | 128 | 0,140 | 3,932 | 4,303 |
| Alcance | 128 | 0,124 | 2,309 | 7,485 |
| Compresión de brazo más contacto | 128 | 0,448 | 1,698 | 5,396 |
| Torsión | 128 | 0,103 | 3,250 | 3,699 |
| Aterrizaje | 128 | 0,379 | 3,748 | 4,387 |
| Liberación súbita | 128 | 0,512 | 2,975 | 2,976 |

Datos adicionales: en el test estándar, el percentil 95 del error puntual es de 1,150 mm y el peor error individual de 22,649 mm. La mayor RMSE por celda en las 64 celdas no vistas es de 0,741 mm (perfil «lower-set» en liberación súbita). En el test original de v1 con 512 clips de forma neutra, el RMSE es de 0,494 mm para v2 y 0,505 mm para v1; el error medio puntual de v2 sube ligeramente de 0,243 a 0,248 mm en ese conjunto. El modelo con forma reduce el RMSE en las 64 celdas frente a su ejecución con forma fija.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (763,2 kB); el presupuesto de memoria lo domina la malla y el motor WebGL, no el modelo.
- GPU recomendadas: cualquier GPU con soporte WebGL; en servidor, no requiere GPU (el modelo cabe en CPU).
- Cabe en GPU de consumo: sí, en cualquier GPU integrada o dedicada con WebGL; también en móvil.
- Opciones de despliegue: ejecución en navegador con Three.js y WebGL; PyTorch para inferencia offline; helper en Python para transferencia a mallas.
- Latencia y throughput estimados: no disponible (se indica un paso de simulación fijo de 60 Hz en navegador, sin cifras de latencia publicadas).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor compara v2 con su versión anterior (v1) y con el simulador maestro, pero no con alternativas de terceros.

| Modelo | Parámetros | Contexto | Rendimiento (RMSE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuzu SoftMotion 2 | 189.952 | No aplica | 0,582 mm (test estándar) | No disponible | Hugging Face |
| Yuzu SoftMotion 1 | No disponible | No aplica | 5,784 mm (test estándar) | No disponible | Mencionado en la model card |
| Simulador maestro (synthetic teacher) | No neuronal | No aplica | Referencia (0 mm) | No disponible | No distribuido |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está entrenado contra un simulador sintético con forma de cuerpo de maniquí deportivo original, por lo que su generalización a anatomías o prendas muy distintas no está verificada.
- Riesgo de alucinación: no aplica como tal, pero sí hay error de predicción; el peor error individual observado en el test estándar es de 22,649 mm, lo que puede ser visible en animaciones con requisitos de precisión milimétrica.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni idiomas. Su dominio se limita a movimiento secundario de cuerpo blando a 60 Hz.
- Restricciones de licencia para uso comercial: la licencia no está disponible en el repositorio, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveats para producción: el modelo es un experimento independiente de Mercury Yuzu 3D Studio; el producto studio se mantiene por separado. La integración con rigs requiere seguir RIG.md y el helper de Python. Los resultados del test original muestran un ligero aumento del error medio puntual de v2 frente a v1 (0,243 a 0,248 mm) en forma neutra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trend2003/yuzu-softmotion
- Demo interactiva 3D (Space): https://huggingface.co/spaces/trend2003/yuzu-softmotion
- Pesos: https://huggingface.co/trend2003/yuzu-softmotion/resolve/main/model.safetensors?download=true
- Guía de integración de rigs: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/RIG.md
- README en chino: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/README.zh.md
- Informe de evaluación (64 celdas y distribuciones de error): https://huggingface.co/trend2003/yuzu-softmotion/blob/main/reports/evaluation.json
- Informe de dataset y particiones: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/reports/dataset.json
- Registro de entrenamiento: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/reports/training.json
- Resultados del split original: https://huggingface.co/trend2003/yuzu-softmotion/blob/main/reports/legacy.json
- Mercury Yuzu 3D Studio: https://uncensorcloud.com/mercury-yuzu/?lang=en&utm_source=huggingface&utm_medium=model_card&utm_campaign=yuzu_softmotion
