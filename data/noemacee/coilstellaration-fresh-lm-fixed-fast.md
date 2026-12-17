# noemacee/coilstellaration-fresh-lm-fixed-fast

## Resumen

`coilstellaration-fresh-lm-fixed-fast` es un artefacto en formato ONNX publicado por el usuario `noemacee` bajo la etiqueta `coilstellaration-bench`, orientado a la resolucion de problemas de diseno de bobinas para reactores de fusion tipo stellarator. No es un modelo de lenguaje generativo al uso: la model card lo describe como una variante hibrida "PCG+Cholesky" de un componente denominado `FreshLM`, con la pista `fixed_shape` activada, y lo empaqueta como grafo ONNX opset 17 de 31,93 MB.

El artefacto combina una red de tokens de bobina equivariante (semilla `coil_equiv_v20`) con un solver numerico que desenrolla iteraciones de Jacobi PCG sobre etapas gruesas de malla `16x16` y `24x24`, aplica un mecanismo de compuerta `chk16` y refina con Cholesky LM sobre una malla `30x30`. El autor reporta metricas de evaluacion local (`n=60`) con `strict=0.9833`, `soft0.9=1.0000`, `mean=0.9997`, `failed=0` y un tiempo de 531,4 ms en CPU de un nucleo con ONNX Runtime.

Su relevancia es acotada pero especifica: se trata de un benchmark de dominio cientifico (optimizacion de bobinas en stellarators) empaquetado para inferencia rapida en CPU, no de un modelo de proposito general. El repositorio tiene 0 descargas y 0 likes, sin licencia ni idiomas declarados, y un tamano de 0,0 GB reportado por Hugging Face, lo que sugiere que los pesos no estan realmente alojados o son inferiores al umbral de redondeo de la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de tokens de bobina equivariante (`coil_equiv_v20`) combinada con solver numerico hibrido PCG+Cholesky desenrollado; grafo ONNX opset 17 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto ONNX de 31,93 MB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

La model card describe un pipeline hibrido con dos componentes diferenciados. Por un lado, una red neuronal equivariante de tokens de bobina (semilla `coil_equiv_v20`) que procesa la representacion geometrica de las bobinas. Por otro, un solver numerico desenrollado que ejecuta iteraciones de Jacobi PCG (precondicionador de gradiente conjugado) sobre etapas de malla gruesa `16x16` y `24x24`, con una compuerta `chk16` que decide cuando pasar a la fase de refinamiento, y un paso final de refinamiento Cholesky LM sobre malla `30x30`.

La variante se marca como `supported_tracks="fixed_shape"`, lo que indica que el modelo opera sobre una geometria de bobina de forma fija predefinida. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa o atencion lineal. El unico dato de evaluacion disponible es el del script `eval_local.py` con `n=60` casos, que reporta `strict=0.9833`, `soft0.9=1.0000`, `mean=0.9997`, `failed=0` y 531,4 ms por evaluacion en CPU de un nucleo con ONNX Runtime.

## Capacidades

- Resolucion de problemas de optimizacion de bobinas para stellarators bajo la pista `fixed_shape`.
- Inferencia en CPU mediante ONNX Runtime, con tiempos del orden de 531,4 ms por evaluacion en un nucleo.
- Ejecucion de un solver numerico hibrido (Jacobi PCG desenrollado + refinamiento Cholesky LM) integrado en el grafo ONNX.
- Compuerta `chk16` para transicion entre etapas de malla gruesa (`16x16`, `24x24`) y refinamiento (`30x30`).
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling, agentes ni multilingue.

## Casos de uso

- Evaluacion de benchmark en stellarators: el artefacto se puede ejecutar con el script `eval_local.py` sobre un conjunto de `n=60` casos para reproducir las metricas reportadas (`strict=0.9833`, `soft0.9=1.0000`, `mean=0.9997`, `failed=0`) y comparar variantes del solver.
- Prototipado de optimizacion de bobinas en CPU: al ser un grafo ONNX de 31,93 MB ejecutable en un nucleo con ONNX Runtime, permite iterar sobre disenos de bobina sin GPU ni infraestructura de entrenamiento.
- Integracion en pipelines de CI para regresion numerica: el tiempo de 531,4 ms por evaluacion en CPU hace viable incluirlo como test de regresion en un flujo de integracion continua que verifique que los cambios en el solver no degradan las metricas `strict` o `soft0.9`.
- Comparacion de estrategias de precondicionamiento: la variante "fixed-fast" puede contrastarse frente a otras variantes del mismo autor (por ejemplo, versiones sin la optimizacion PCG+Cholesky) para medir el impacto en tiempo y precision.
- Investigacion en solvers desenrollados: el diseno (Jacobi PCG desenrollado con compuerta `chk16` y refinamiento Cholesky LM) sirve como referencia reproducible para estudiar hibridos entre redes equivariantes y metodos numericos clasicos.
- Despliegue en entornos con recursos limitados: al no requerir GPU y ocupar 31,93 MB, es adecuado para entornos de evaluacion aislados o contenedores ligeros donde no se dispone de acelerador.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la evaluacion local reportada por el autor (`eval_local.py`, `n=60`, CPU de un nucleo con ONNX Runtime):

| Metrica | Valor |
|---|---|
| `strict` | 0,9833 |
| `soft0.9` | 1,0000 |
| `mean` | 0,9997 |
| `failed` | 0 |
| Tiempo por evaluacion | 531,4 ms |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto esta disenado para ejecucion en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles; no se documenta soporte GPU.
- Cabe en consumer GPU: no aplica (inferencia en CPU).
- Opciones de despliegue: ONNX Runtime (CPU), con el script `eval_local.py` proporcionado por el autor.
- Latencia y throughput estimados: 531,4 ms por evaluacion en CPU de un nucleo con ONNX Runtime, segun el autor.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El artefacto pertenece a un benchmark de dominio especifico (`coilstellaration-bench`) y no se han identificado alternativas publicas con las que contrastarlo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `coilstellaration-fresh-lm-fixed-fast` | no disponible | no aplica | `strict=0.9833`, `mean=0.9997` (n=60) | no disponible | ONNX, 31,93 MB |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes, y el tamano reportado es 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o son inferiores al umbral de redondeo de Hugging Face; conviene verificar la integridad de los ficheros antes de usarlo.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- La pista `fixed_shape` implica que el modelo solo opera sobre geometrias de bobina de forma fija; no se documenta generalizacion a otras formas.
- Las metricas reportadas (`strict=0.9833`, `soft0.9=1.0000`, `mean=0.9997`) provienen de una evaluacion local con `n=60` casos y no han sido verificadas de forma independiente.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el artefacto no es un modelo de lenguaje; estos criterios no aplican.
- No se dispone de informacion sobre el dataset de entrenamiento, la composicion de los datos ni el proceso de validacion, lo que limita la evaluacion de su robustez fuera del conjunto de evaluacion local.
- El artefacto esta ligado a un benchmark concreto (`coilstellaration-bench`) y no debe interpretarse como un modelo de proposito general.

## Enlaces

- Hugging Face: https://huggingface.co/noemacee/coilstellaration-fresh-lm-fixed-fast
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
