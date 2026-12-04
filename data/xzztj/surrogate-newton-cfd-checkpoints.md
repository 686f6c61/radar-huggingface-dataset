# xzztj/surrogate-newton-cfd-checkpoints

## Resumen

Surrogate–Newton CFD checkpoints es un repositorio de pesos de dos modelos surrogate disenados para acelerar simulaciones de dinámica de fluidos computacional (CFD) en régimen estacionario. Lo desarrolla el autor xzztj y acompaña al trabajo "Surrogate–Newton coupling enables fast and reliable steady CFD for out-of-distribution geometries". Cada modelo predice un estado estacionario que se usa como condición inicial de un flujo de trabajo completo approximate Newton–Krylov a Newton–Krylov.

El repositorio contiene dos checkpoints independientes: un modelo 2D para perfiles aerodinámicos (airfoil_2d) basado en una arquitectura FSB–DiT con 90.528.219 parámetros, y un modelo 3D para alas (wing_3d) basado en FSB–HM-FNO con 2.980.214.576 parámetros, exportado en ocho shards FP32 que suman 22,62 GB. No se trata de un modelo de lenguaje: es un modelo científico de aprendizaje automático para campos de flujo.

La relevancia actual radica en que estos surrogates permiten reducir el coste de convergencia de simulaciones CFD estacionarias, especialmente en geometrías fuera de distribución, al proporcionar una inicialización cercana a la solución. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se distribuye bajo licencia BSD 3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | airfoil_2d: FSB–DiT; wing_3d: FSB–HM-FNO |
| Parametros totales | airfoil_2d: 90.528.219; wing_3d: 2.980.214.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada estructurada por malla) |
| Tipos de cuantizacion | no disponible; exportacion en FP32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD 3-Clause |
| Formato de pesos | shards FP32 de PyTorch; exportacion EMA para airfoil_2d; manifiesto complete.json para wing_3d |

## Arquitectura y entrenamiento

El modelo airfoil_2d emplea una arquitectura FSB–DiT (Diffusion Transformer orientado a campos estructurados) con 90.528.219 parámetros. El checkpoint corresponde a la etapa 2, paso global 648.500, y el archivo publicado es la exportación de inferencia con pesos EMA. El modelo wing_3d emplea FSB–HM-FNO (Fourier Neural Operator con atención multi-escala jerárquica) con 2.980.214.576 parámetros, tras 2.220 épocas completadas y paso global 1.000.320, exportado en ocho shards FP32 de solo modelo (22,62 GB en total).

La entrada del modelo de perfil incluye descriptores de geometría, número de Mach, ángulo de ataque, logaritmo del número de Reynolds y coordenadas de malla estructurada. Predice densidad adimensional, velocidad en dirección de la corriente, velocidad transversal, presión y la variable de trabajo de Spalart–Allmaras sobre una malla O-grid centrada en celdas de 84 por 304, con un tensor configurado de 88 por 304 posiciones. El modelo de ala recibe descriptores de planta y sección, condiciones de operación y coordenadas de bloques estructurados, y predice seis canales (los cinco anteriores más velocidad transversal de envergadura) sobre 13 bloques y 3.527.680 celdas.

Ambos modelos aplican una transformación logarítmica a la variable de turbulencia: log(1 + k_nu · nu_tilde), con k_nu = 158675.10797084763 para el perfil y 298468.7055413407 para el ala. Los nodos puente del perfil son 999, 874, 499, 124, 80, 40, 20 y 0, tomando la predicción tras la sexta evaluación de red en 40; los del ala son 999, 749, 499, 249, 10 y 0, con cinco evaluaciones en los nodos no nulos. No se detalla en la información disponible la composición exacta del dataset de entrenamiento ni el uso de RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Predicción de campos de flujo estacionarios 2D sobre mallas O-grid estructuradas para perfiles aerodinámicos.
- Predicción de campos de flujo estacionarios 3D sobre bloques estructurados para geometrías de ala.
- Generación de condiciones iniciales para flujos de trabajo approximate Newton–Krylov a Newton–Krylov.
- Modelado de turbulencia mediante la variable de trabajo de Spalart–Allmaras con transformación logarítmica.
- Generalización a geometrías fuera de distribución (out-of-distribution), según el título del trabajo asociado.
- Reproducción de los seis campos predichos en el ejemplo DLR-F6 en FP32 respecto al checkpoint de entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Inicialización de simulaciones CFD estacionarias: el surrogate predice un estado cercano a la solución que se usa como condición inicial del solver Newton–Krylov, reduciendo el número de iteraciones hasta convergencia.
- Diseño aerodinámico de perfiles: evaluación rápida de coeficientes y campos de flujo para distintas combinaciones de Mach, ángulo de ataque y Reynolds antes de lanzar simulaciones completas.
- Análisis de alas en 3D: predicción de campos sobre 13 bloques y 3.527.680 celdas para explorar configuraciones de planta y sección.
- Estudios de sensibilidad y optimización: el bajo coste de inferencia frente a una simulación completa permite barrer parámetros de operación y geometría en bucles de optimización.
- Validación cruzada con solvers clásicos: comparar la predicción del surrogate con la solución convergida para detectar regímenes donde la inicialización es pobre.
- Docencia y prototipado en CFD: disponer de un estado inicial razonable para experimentar con mallas y condiciones de contorno sin esperar a la convergencia desde cero.
- Reproducción de resultados científicos: los checkpoints y el código permiten replicar las figuras y casos del artículo asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la verificación cualitativa de que la exportación reproduce los seis campos predichos del checkpoint de entrenamiento en FP32 sobre el ejemplo DLR-F6, sin cifras de error ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para airfoil_2d: no disponible con precisión; con 90,5 M de parámetros en FP32 el peso ronda los 0,36 GB, por lo que cabe en GPUs de consumo.
- VRAM estimada para wing_3d: los ocho shards FP32 suman 22,62 GB, por lo que se necesita al menos una GPU con 24 GB o más para cargar el modelo completo en FP32.
- GPU recomendadas: para wing_3d, A100 (40/80 GB), H100 o RTX 4090 (24 GB, al límite); para airfoil_2d, cualquier GPU consumer con 4 GB o más.
- Cabe en GPU consumer: airfoil_2d sí; wing_3d solo en modelos con 24 GB o más y sin margen amplio.
- Opciones de despliegue: inferencia con PyTorch usando el código de release de FSB–HM-FNO y el manifiesto de shards; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este dominio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros surrogates CFD comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Dominio restringido: solo CFD estacionario; no es un modelo de propósito general ni de lenguaje.
- Dependencia de la malla: las entradas y salidas están definidas sobre mallas y bloques concretos (O-grid 84×304 en 2D; 13 bloques en 3D), lo que limita su uso a topologías compatibles.
- Requiere usar el archivo de normalización empaquetado con cada modelo y los valores k_nu especificados; ignorarlos produce predicciones incorrectas.
- El checkpoint de airfoil_2d es una exportación EMA de la etapa 2; su comportamiento puede diferir del modelo de entrenamiento completo.
- El modelo wing_3d exige cargar ocho shards FP32 y respetar el manifiesto complete.json para asignar bloques a shards.
- Riesgo de extrapolación deficiente en geometrías muy alejadas de la distribución de entrenamiento, pese al enfoque out-of-distribution del trabajo.
- Licencia BSD 3-Clause: permite uso comercial con atribución y sin endoso; revisar los términos exactos antes de redistribuir.
- No se documentan sesgos sociales (no aplica), pero sí posibles sesgos hacia los regímenes y geometrías presentes en el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/xzztj/surrogate-newton-cfd-checkpoints
- Código del modelo de perfil: https://github.com/LeiMingcheng/surrogate-newton-cfd
- Código del modelo de ala: https://github.com/LeiMingcheng/structured-wing-surrogate-cfd
- Dataset en Figshare: https://doi.org/10.6084/m9.figshare.35160028
