# uncle-vlad/insurance-premium-linreg

## Resumen

`uncle-vlad/insurance-premium-linreg` es un modelo de regresion lineal implementado en PyTorch que estima el coste medico anual esperado de un cliente de seguro (en USD) y lo transforma en una prima mediante la formula `premium = max(expected_cost × 1.25, 500)`. Lo desarrolla el usuario uncle-vlad como material educativo, no como herramienta actuarial. El modelo completo es una unica capa `nn.Linear` con 9 pesos mas sesgo, es decir, 30 parametros totales segun los safetensors publicados.

El interes del modelo es didactico: muestra el ciclo completo de un modelo tabular de regresion end-to-end (normalizacion almacenada como buffers, exportacion a safetensors, carga via `from_pretrained` y una API de inferencia con `quote()`), aplicado a un caso de negocio reconocible como es el pricing de seguros. No emplea arquitectura transformer ni procesamiento de lenguaje: es un regresor tabular puro sobre cinco variables de entrada.

Su relevancia actual es limitada fuera del ambito docente: el repositorio no tiene descargas, el dataset de entrenamiento es pequeno (1338 filas de datos estadounidenses) y el propio autor advierte que no sustituye a un GLM actuarial. Resulta util como referencia minima de pipeline de regresion tabular y como ejemplo de tratamiento de atributos protegidos (exclusion del sexo como factor tarifario).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal (una capa `nn.Linear`, 9 entradas + sesgo) |
| Parametros totales | 30 (9 pesos + 1 sesgo + estadisticas de normalizacion como buffers) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es una regresion lineal simple: recibe 9 caracteristicas derivadas (`age`, `bmi`, `children`, `smoker`, `region_northwest`, `region_southeast`, `region_southwest`, `age_sq_centered` y `smoker_x_obese`) y produce el coste medico esperado. Las estadisticas de normalizacion se guardan como buffers dentro de `model.safetensors`, de modo que la API acepta las variables en sus unidades originales. La ingenieria de caracteristicas incluye un termino cuadratico centrado en la edad (`(age − 40)²`) y una interaccion entre fumador y obesidad (`smoker AND bmi ≥ 30`), que capturan no linealidades basicas del coste sanitario.

El entrenamiento se realizo sobre el esquema del dataset publico "Medical Cost Personal" (1338 filas, datos de EE. UU.), con particion train/test. No se documenta en la model card el numero de epocas, la funcion de perdida exacta (presumiblemente MSE), el optimizador ni si hubo regularizacion. No hay RLHF, DPO ni ajuste por preferencias: es un ajuste supervisado clasico sobre datos tabulares. La decision de excluir el sexo como factor tarifario responde a la prohibicion europea de precios basados en genero (sentencia Test-Achats, vigente desde el 21 de diciembre de 2012).

## Capacidades

- Prediccion de coste medico anual esperado (USD) a partir de variables demograficas y de salud.
- Calculo de prima con margen del 25 % y suelo de 500 USD.
- Regresion tabular con caracteristicas derivadas (termino cuadratico de edad e interaccion fumador-obesidad).
- API de inferencia de alto nivel (`quote()`) que acepta diccionarios con las variables en unidades originales.
- Carga directa desde Hugging Face mediante `from_pretrained` y `hf_hub_download`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No procesa texto, imagen ni audio: solo vectores de 9 caracteristicas numericas y categoricas codificadas.

## Casos de uso

- Docencia de pipelines de regresion tabular: sirve como ejemplo minimo reproducible de entrenamiento, exportacion a safetensors y publicacion en Hugging Face, con una API de inferencia clara para alumnos.
- Prototipado de calculadoras de primas: permite montar una demo funcional de cotizacion a partir de edad, IMC, dependientes, tabaquismo y region, antes de sustituirla por un GLM real.
- Pruebas de integracion de serving: al ser tan ligero, es util para validar pipelines de despliegue (endpoints, contenedores, tests de humo) sin coste de GPU.
- Ejemplo de cumplimiento normativo: ilustra como excluir atributos protegidos (sexo) del conjunto de caracteristicas y documentar la decision en la model card.
- Analisis de sensibilidad educativos: permite estudiar como varian las primas ante cambios en IMC o tabaquismo con un modelo transparente e interpretable (coeficientes lineales).
- Referencia de comparacion (baseline): sirve como linea base trivial frente a modelos mas complejos (gradient boosting, GLM Tweedie) en experimentos de pricing con el dataset Medical Cost Personal.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test reservado:

| Metrica | Valor |
|---|---|
| MAE (USD) | 2.373 |
| RMSE (USD) | 4.249 |
| R² | 0,866 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula (menos de 1 MB de pesos); cabe en CPU sin problema.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna ejecuta la inferencia en microsegundos.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo con `from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un regresor tabular).
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo (una multiplicacion matricial de 9x1) la latencia es del orden de microsegundos por peticion en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (regresion lineal tabular para pricing de seguros) con los que establecer una tabla de comparacion fiable.

## Limitaciones y advertencias

- Modelo educativo, no una herramienta de pricing actuarial: el pricing real usa GLM (Tweedie, frecuencia-severidad), cargas de gastos, regulacion y reglas de suscripcion.
- Entrenado con un dataset estadounidense pequeno (1338 filas); no transfiere a otros mercados ni poblaciones.
- Modelo lineal: los errores crecen para clientes de coste alto (RMSE muy superior al MAE) y las predicciones pueden ser demasiado bajas para jovenes sanos, de ahi el suelo de prima de 500 USD.
- La region puede actuar como proxy de atributos protegidos; el autor recomienda auditar la equidad antes de cualquier uso real.
- Riesgo de alucinacion no aplica (no genera texto), pero si hay riesgo de extrapolacion erronea fuera del rango de entrenamiento.
- La licencia MIT permite uso comercial del codigo y los pesos, pero debe verificarse la licencia del dataset de origen antes de redistribuir derivados.
- No se documentan sesgos medidos ni evaluaciones de fairness mas alla de la exclusion del sexo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uncle-vlad/insurance-premium-linreg
- Dataset de origen (esquema Medical Cost Personal): no se proporciona enlace directo en la informacion disponible.
- Paper o blog del autor: no disponible.
- Repositorio de codigo adicional: no disponible.
