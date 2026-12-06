# PINNeAPPle-Labs/rover-contact-grc1-viper

## Resumen

`rover_contact_grc1_viper` es un surrogate physics-informed (PINN) que aproxima el modelo de Wong-Reece de contacto rueda-suelo para la rueda del rover lunar VIPER de la NASA sobre el simulant lunar GRC-1. Lo desarrolla PINNeAPPle-Labs como parte del zoo de modelos PINNeAPPle, y sustituye la evaluacion numerica por cuadratura adaptativa del modelo fisico por una red neuronal de inferencia inmediata, manteniendo las restricciones fisicas del problema.

El modelo resuelve una regresion tabular de dos entradas (ratio de deslizamiento y hundimiento) a tres salidas (fuerza de traccion, carga normal y par motor). Es relevante porque permite integrar el contacto rueda-suelo en bucles de simulacion o control de rover en tiempo real, donde evaluar el modelo analitico completo resulta demasiado costoso.

Se trata de una red MLP tanh residual con random Fourier features, de solo 78.179 parametros, entrenada con restricciones fisicas suaves y validada contra el modelo de referencia con R² superior a 0,99999 en las tres salidas. No es un modelo de lenguaje: es un componente de simulacion de terramechanica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual tanh con random Fourier features (4 bloques x 96 ocultas, 16 features de Fourier, escala 2.0) |
| Parametros totales | 78.179 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (regresion tabular) |
| Tipos de cuantizacion | no disponible (pesos safetensors y ONNX en FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La red `contact_net` es un MLP residual con activacion tanh y random Fourier features de entrada (16 componentes, escala 2.0, semilla 0), con 4 bloques de 96 neuronas ocultas. Aproxima el modelo de Wong-Reece para rueda rigida con grousers sobre suelo deformable, que combina presion-hundimiento de Bekker y cizalladura de Janosi-Hanamoto, incorporando slip-sinkage con exponente n = n0 + n1·s (Ding et al. 2010/2011), con n0 = 0.8 y n1 = 0.8 para GRC-1.

El entrenamiento usa restricciones fisicas suaves: monotonía de la carga normal con el hundimiento (dFz/dz ≥ 0), monotonía de la traccion con el deslizamiento para slip ≤ 0.3 (dFx/ds ≥ 0), limite de traccion de Mohr-Coulomb y condicion de par My ≥ R·Fx. Los datos de entrenamiento se generan evaluando el modelo de Wong-Reece por cuadratura adaptativa; la validacion usa 2000 estados Latin-hypercube disjuntos (semilla 1000). La configuracion fisica exacta queda registrada en `data_lineage.physics` y `config.json`.

## Capacidades

- Regresion tabular de fuerzas de contacto rueda-suelo: drawbar pull (Fx, N), carga normal (Fz, N) y par motor (My, N·m) a partir de slip y hundimiento.
- Evaluacion rapida del modelo fisico de Wong-Reece sin cuadratura numerica.
- Respeto de restricciones fisicas: monotonias, limite de traccion de Mohr-Coulomb y cota de par.
- Exportacion a ONNX para despliegue en entornos sin PyTorch.
- Rango de validez definido: slip en [-0.4, 0.9], hundimiento en [0.002, 0.06] m.
- Verificacion de configuracion fisica mediante `ZooContactSurrogate.check_physics`.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: no es un modelo generativo.

## Casos de uso

- Simulacion de movilidad de rover en tiempo real: sustituir la evaluacion por cuadratura del modelo de Wong-Reece por una pasada de red de 78k parametros permite integrar el contacto rueda-suelo dentro de bucles de simulacion a alta frecuencia.
- Control de traccion y anti-deslizamiento: dado el slip medido y el hundimiento estimado, obtener Fx, Fz y My para alimentar un controlador de par motor en el rover.
- Planificacion de trayectorias sobre regolito: estimar la traccion disponible en funcion del deslizamiento previsto para decidir rutas evitando zonas de bajo agarre.
- Diseno de ruedas: barrido parametrico de slip y hundimiento para caracterizar curvas de traccion y par de la rueda VIPER sobre GRC-1 en fase de diseno.
- Validacion cruzada de simuladores: usar el surrogate como referencia rapida para comprobar la coherencia de otros simuladores de terramechanica.
- Docencia e investigacion en terramechanica planetaria: demo interactiva en el Space de PINNeAPPle para explorar predicciones y bandas de error sin instalar nada.
- Integracion en gemelos digitales de rover: alimentar el estado de contacto en un gemelo digital con latencia minima y pesos ONNX.

## Benchmarks y rendimiento

Validacion contra el modelo de Wong-Reece por cuadratura adaptativa sobre 2000 estados Latin-hypercube held-out (semilla 1000):

| Metrica | Valor |
|---|---|
| test/Fx_rmse_N | 0,220 |
| test/Fx_max_abs_N | 1,696 |
| test/Fx_r2 | 0,9999991 |
| test/Fz_rmse_N | 0,470 |
| test/Fz_max_abs_N | 5,374 |
| test/Fz_r2 | 0,9999982 |
| test/My_rmse_Nm | 0,0707 |
| test/My_max_abs_Nm | 0,617 |
| test/My_r2 | 0,9999985 |
| test/n | 2000 |

Nota: el error del modelo fisico subyacente frente a ensayos publicados de rueda unica es de 4-14 N en drawbar pull, mayor que el error propio del surrogate. No se han publicado resultados de benchmarks frente a otros surrogates en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32; cabe en cualquier GPU, CPU o incluso microcontrolador con runtime ONNX.
- GPU recomendadas: no requiere GPU; cualquier CPU es suficiente. Opcionalmente RTX 4090, A100 o H100 para lotes masivos de inferencia.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, etc.) y en CPU.
- Opciones de despliegue: PyTorch, ONNX Runtime, libreria `pinneapple`; no aplica vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada; por tamano, la inferencia por muestra es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rover_contact_grc1_viper | 78.179 | no aplica | Surrogate Wong-Reece GRC-1 / VIPER | Apache 2.0 | Hugging Face |
| Wong-Reece analitico (referencia) | no aplica | no aplica | Modelo fisico exacto | no disponible | Implementacion en PINNeAPPle |
| Otros surrogates PINN de terramechanica | no disponible | no disponible | Contacto rueda-suelo | no disponible | no disponible |

No se dispone de informacion sobre otros surrogates comparables en la busqueda realizada.

## Limitaciones y advertencias

- Solo es tan bueno como el modelo de Wong-Reece: frente a ensayos publicados de rueda unica, el RMSE de drawbar pull del modelo fisico es de 4-14 N (datos digitalizados), superior al error del surrogate.
- Un unico suelo (GRC-1) y una unica rueda (VIPER, R 0.25 m, b 0.20 m, 24 grousers).
- Angulo de deslizamiento fijo a 0.0 grados: no modela fuerza lateral.
- Solo regimen estacionario.
- El slip-sinkage hace que las fuerzas presenten un cambio de pendiente en slip cero; la red suaviza ese punto en un pequeno intervalo de slip.
- Fuera del rango de validez (slip en [-0.4, 0.9], hundimiento en [0.002, 0.06] m) las predicciones no estan garantizadas.
- Riesgo de alucinacion no aplica (no es un modelo generativo), pero si de extrapolacion no fiable fuera del dominio de entrenamiento.
- Licencia Apache 2.0 permite uso comercial con atribucion; verificar la cita indicada por el autor.
- La validacion fisica cubre solution_verification y validation, pero no hay evidencia en code_verification, uncertainty, robustness ni applicability (credibilidad 0 en esos factores).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/rover-contact-grc1-viper
- Dataset de entrenamiento: https://huggingface.co/datasets/PINNeAPPle-Labs/rover-contact-grc1-viper
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
- Demo interactiva del zoo: https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
