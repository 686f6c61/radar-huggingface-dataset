# thelamapi/Next-Federation

## Resumen

Next Federation es un artefacto de simulación de aprendizaje federado publicado por el usuario thelamapi en Hugging Face. No es un modelo de lenguaje ni una red neuronal de gran escala: contiene los pesos de un perceptrón multicapa (MLP) de 64→32→10 entrenado para clasificar dígitos, junto con el código de inferencia asociado. El objetivo del proyecto es comparar tres estrategias de entrenamiento federado (FedAvg, FedProx y entrenamiento local aislado) bajo distintos grados de heterogeneidad de datos (sesgo de etiquetas Dirichlet) y de abandono de clientes (dropout).

El interés del artefacto es metodológico y educativo: ofrece un banco de pruebas reproducible con resultados agregados sobre cinco semillas, métricas de precisión global, precisión del peor cliente y tráfico de comunicación. Los pesos publicados corresponden al modelo global FedProx obtenido con α=0,5, dropout 0,3 y semilla 0.

La relevancia es acotada: sirve como referencia didáctica para quienes quieran entender el comportamiento de FedAvg frente a FedProx en escenarios de datos no IID, pero no constituye un modelo de propósito general ni un sistema desplegable en producción real. Todo el entrenamiento se ejecutó en un único proceso, sin dispositivos reales ni mecanismos de privacidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP 64→32→10 con activación ReLU y softmax |
| Parámetros totales | no disponible (no se indica el recuento explícito; la topología implica 64·32 + 32 + 32·10 + 10 = 2.410 pesos y sesgos) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia; entrada de 64 píxeles) |
| Tipos de cuantización | no disponible (pesos en `model.json`, presumiblemente float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | JSON (`model.json`) |
| Librería | numpy |
| Entrada | Vector de 64 enteros en rango 0..16 (píxeles) |
| Salida | Distribución de probabilidad sobre 10 clases (dígitos) |
| Dataset | Dígitos (8x8, 64 píxeles), 360 muestras de test global |
| Clientes simulados | 10 |
| Rondas de entrenamiento | 40 |
| Épocas locales | 2 |
| Tasa de aprendizaje | 0,3 |
| μ de FedProx | 0,01 |
| Tamaño de minibatch | 20 |

## Arquitectura y entrenamiento

El modelo es un perceptrón multicapa de tres capas (64 entradas, 32 unidades ocultas con ReLU, 10 salidas con softmax) entrenado con entropía cruzada y SGD por minibatch de tamaño 20. No hay mecanismos de atención, normalización por lotes ni regularización más allá de la implícita en el esquema federado. La entrada son 64 píxeles enteros en el rango 0..16, correspondientes al dataset de dígitos de 8x8.

El entrenamiento federado simula 10 clientes con particiones de datos generadas mediante sesgo de etiquetas Dirichlet (α ∈ {0,1; 0,5; 5,0}) y abandono independiente por cliente y ronda (p ∈ {0,0; 0,3}). Se comparan tres regímenes: FedAvg (media ponderada por muestras de las actualizaciones recibidas), FedProx (que añade un término proximal (μ/2)‖w − w_global‖² a cada paso local) y entrenamiento local aislado. La hiperparametrización (lr y μ) se seleccionó sobre un conjunto de validación separado con semillas de desarrollo 100–101. Los pesos liberados corresponden a la ejecución FedProx con α=0,5, dropout 0,3 y semilla 0. El Space asociado ejecuta un port a JavaScript con paridad verificada frente a Node en cuatro ejecuciones fijas (diferencia absoluta máxima 0).

## Capacidades

- Clasificación de dígitos a partir de vectores de 64 píxeles (8x8) en el rango 0..16.
- Inferencia mediante la función `predict(spec, pixels)` del módulo `inference`, que devuelve probabilidades por clase.
- Reproducción de experimentos federados: el artefacto documenta y permite replicar FedAvg, FedProx y entrenamiento local bajo distintos niveles de heterogeneidad y dropout.
- Simulación interactiva en el Space asociado, con ajuste de sesgo, dropout, número de clientes y rondas, y reentrenamiento de los tres métodos en el navegador.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de pensamiento.
- No procesa texto ni secuencias; su ámbito es exclusivamente la clasificación tabular de píxeles.

## Casos de uso

- Docencia sobre aprendizaje federado: el artefacto permite ilustrar en clase la diferencia entre FedAvg y FedProx con resultados numéricos reproducibles y un Space interactivo donde modificar el sesgo de datos y el dropout.
- Validación de pipelines de simulación federada: sirve como caso de referencia para comprobar que una implementación propia de FedAvg o FedProx produce cifras coherentes con las publicadas (precisión global, peor cliente, tráfico).
- Estudio del impacto del sesgo de etiquetas: con α=0,1 la precisión del peor cliente cae a 0,784 ± 0,100 frente a 0,880 ± 0,013 con α=5,0, lo que permite analizar experimentalmente la relación entre heterogeneidad y equidad entre clientes.
- Análisis del coste de comunicación: la métrica de tráfico (7,7 MB sin dropout, 6,5 MB con dropout 0,3, 0 MB en entrenamiento local) facilita comparaciones cuantitativas de eficiencia de comunicación entre estrategias.
- Prueba de mecanismos de tolerancia a fallos: el parámetro de dropout permite evaluar cómo se degrada (o no) la convergencia cuando se pierden actualizaciones de clientes, útil para diseñar políticas de reintento o agregación parcial.
- Prototipado de inferencia ligera en entornos con numpy: al ser un MLP de 2.410 parámetros en JSON, puede integrarse en scripts de demostración o tests de integración sin dependencias de frameworks de deep learning.
- Referencia para portar simulaciones a JavaScript: la paridad documentada entre la implementación Python y el port JS del Space sirve como plantilla para proyectos que necesiten ejecutar el mismo experimento en navegador y en servidor.

## Benchmarks y rendimiento

Resultados publicados en la model card (5 semillas por configuración, 40 rondas, 2 épocas locales, lr 0,3, μ 0,01). Conjunto de test global: 360 dígitos nunca usados en entrenamiento ni ajuste. "Peor cliente" es la precisión mínima sobre el 20 % retenido de cada cliente.

| Configuración | Método | Precisión global | Peor cliente | Media por cliente | Tráfico (MB) |
|---|---|---:|---:|---:|---:|
| α=0,1, dropout=0,0 | FedAvg | 0,934 ± 0,011 | 0,784 ± 0,100 | 0,940 | 7,7 |
| α=0,1, dropout=0,0 | FedProx | 0,934 ± 0,011 | 0,784 ± 0,100 | 0,940 | 7,7 |
| α=0,1, dropout=0,0 | Solo local | 0,357 ± 0,011 | 0,448 ± 0,391 | 0,920 | 0,0 |
| α=0,1, dropout=0,3 | FedAvg | 0,928 ± 0,019 | 0,776 ± 0,090 | 0,934 | 6,5 |
| α=0,1, dropout=0,3 | FedProx | 0,929 ± 0,018 | 0,769 ± 0,090 | 0,932 | 6,5 |
| α=0,1, dropout=0,3 | Solo local | 0,357 ± 0,011 | 0,448 ± 0,391 | 0,920 | 0,0 |
| α=0,5, dropout=0,0 | FedAvg | 0,953 ± 0,004 | 0,866 ± 0,031 | 0,947 | 7,7 |
| α=0,5, dropout=0,0 | FedProx | 0,952 ± 0,003 | 0,866 ± 0,031 | 0,948 | 7,7 |
| α=0,5, dropout=0,0 | Solo local | 0,657 ± 0,019 | 0,674 ± 0,092 | 0,881 | 0,0 |
| α=0,5, dropout=0,3 | FedAvg | 0,952 ± 0,005 | 0,860 ± 0,025 | 0,949 | 6,5 |
| α=0,5, dropout=0,3 | FedProx | 0,952 ± 0,006 | 0,860 ± 0,025 | 0,949 | 6,5 |
| α=0,5, dropout=0,3 | Solo local | 0,657 ± 0,019 | 0,674 ± 0,092 | 0,881 | 0,0 |
| α=5,0, dropout=0,0 | FedAvg | 0,961 ± 0,004 | 0,880 ± 0,013 | 0,956 | 7,7 |
| α=5,0, dropout=0,0 | FedProx | 0,960 ± 0,005 | 0,880 ± 0,013 | 0,955 | 7,7 |
| α=5,0, dropout=0,0 | Solo local | 0,871 ± 0,006 | 0,755 ± 0,074 | 0,883 | 0,0 |
| α=5,0, dropout=0,3 | FedAvg | 0,960 ± 0,005 | 0,890 ± 0,013 | 0,955 | 6,5 |
| α=5,0, dropout=0,3 | FedProx | 0,959 ± 0,005 | 0,890 ± 0,013 | 0,955 | 6,5 |
| α=5,0, dropout=0,3 | Solo local | 0,871 ± 0,006 | 0,755 ± 0,074 | 0,883 | 0,0 |

Observaciones destacables de los datos: FedAvg y FedProx son indistinguibles dentro del margen de error en todas las configuraciones; el dropout apenas degrada la precisión global (0,934 → 0,928 con α=0,1) pero reduce el tráfico un 15,6 % (7,7 → 6,5 MB); el entrenamiento local aislado sufre una caída severa de precisión global con α=0,1 (0,357) por la ausencia de agregación.

## Requisitos de hardware

- VRAM estimada: despreciable (el modelo tiene 2.410 parámetros; los pesos en JSON ocupan del orden de decenas de kilobytes en float32).
- GPU recomendadas: ninguna en particular. Los experimentos se registraron en una NVIDIA L4, pero la inferencia y el reentrenamiento caben holgadamente en CPU.
- GPU de consumo: cabe en cualquier GPU consumer e incluso en CPU sin aceleración; no requiere CUDA.
- Opciones de despliegue: ejecución directa con numpy mediante el módulo `inference`; el Space asociado ofrece un port a JavaScript ejecutable en navegador; no aplica soporte de vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño del MLP, la inferencia de un lote es del orden de microsegundos a milisegundos en CPU.
- Almacenamiento: mínimo; el artefacto completo (pesos JSON más código) ocupa menos de un megabyte.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El artefacto no es un modelo de lenguaje, por lo que las comparativas habituales (parámetros, contexto, benchmarks de razonamiento) no aplican. Como referencias conceptuales del mismo ámbito cabría citar implementaciones de FedAvg y FedProx en frameworks como Flower, TensorFlow Federated o FedML, pero no se han proporcionado datos de esas alternativas en la información disponible.

| Criterio | Next Federation | Alternativas federadas (Flower, TFF, FedML) |
|---|---|---|
| Tipo de artefacto | Simulación concreta con pesos publicados | Frameworks de orquestación |
| Parámetros del modelo | 2.410 (MLP) | Depende del modelo del usuario |
| Contexto | no aplica | no aplica |
| Licencia | CC-BY-4.0 | no disponible |
| Disponibilidad | Hugging Face (repo y Space) | no disponible |

## Limitaciones y advertencias

- Simulación, no despliegue real: todos los clientes se ejecutan en un único proceso; no hay dispositivos reales, heterogeneidad de sistema, stragglers ni mecanismos de privacidad (ni siquiera ruido diferencial o agregación segura).
- El dropout se modela como independiente por cliente y ronda; en entornos reales las caídas suelen estar correlacionadas (cortes de red, ventanas de mantenimiento), lo que puede cambiar el comportamiento de la agregación.
- Dataset pequeño y limpio (dígitos 8x8); los resultados no son extrapolables a datos ruidosos, de alta dimensionalidad o con etiquetas ambiguas.
- Los números describen únicamente esta simulación; no deben citarse como evidencia general del rendimiento de FedAvg o FedProx.
- El modelo publicado solo clasifica dígitos; no genera texto, no razona, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de sobreinterpretar los resultados como válidos para federaciones reales.
- Sesgos: el sesgo de etiquetas Dirichlet es una elección sintética; no refleja necesariamente distribuciones reales de datos entre organizaciones.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se han documentado restricciones adicionales, pero conviene verificar los términos exactos antes de un uso productivo.
- Mantenimiento: el repositorio registra 0 descargas y 1 like en el momento de la consulta; es un artefacto de autor único sin gobernanza ni soporte.
- Fecha de creación registrada: 2026-11-19, dato que conviene contrastar por si procede de un error de metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thelamapi/Next-Federation
- Space interactivo: https://huggingface.co/spaces/thelamapi/Next-Federation
- Imagen de portada: https://cdn-uploads.huggingface.co/production/uploads/67d46bc5fe6ad6f6511d6f44/7aOAX3z_0gj8LiaUftjh7.png
- Previsualización de benchmarks: `preview.png` (referenciada en la model card, sin URL absoluta disponible)
- Papers, blogs y repos adicionales: no disponibles en la información proporcionada.
