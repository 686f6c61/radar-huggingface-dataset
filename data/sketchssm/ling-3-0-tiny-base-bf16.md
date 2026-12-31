# SketchSSM/Ling-3.0-tiny-base-BF16

## Resumen

`SketchSSM/Ling-3.0-tiny-base-BF16` no es un modelo de lenguaje en sentido estricto, sino un fichero de calibracion portable (`calibration.pt`, 8.991.429 bytes) para el proyecto SketchSSM aplicado al modelo base `inclusionAI/Ling-3.0-tiny-base`. Contiene la base de sketch compartida por grupo y las puntuaciones de asignacion Full-Gram necesarias para derivar, en tiempo de carga, la tabla de rangos por cabeza y los frames ordenados para cualquier rango medio solicitado. No incluye pesos del modelo.

El modelo subyacente, Ling 3.0 Tiny Base, emplea Kimi Delta Attention (KDA), un mecanismo de atencion lineal de tipo state-space, con 18 capas recurrentes calibradas (capas 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21 y 22), 16 cabezas de estado por capa y dimensiones de clave y valor de 128 cada una. La calibracion se recolecto con pesos en BF16 en la revision `bab7297fa02713af237e378bf21107718b8e0e1a` del modelo base, por lo que la base y las puntuaciones dependen de esos pesos concretos.

Su relevancia es practica: permite desplegar Ling 3.0 Tiny Base con soporte SketchSSM en vLLM (`--sketchssm`) o exportar frames con el paquete `sketchssm`, reduciendo el coste de las capas recurrentes mediante rangos bajos (por ejemplo, rango medio 8 con 288 cabezas en modo sketch y 0 en modo denso). Se publica bajo Apache 2.0, igual que el repositorio SketchSSM, y debe usarse ademas bajo la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base con Kimi Delta Attention (KDA), atencion lineal de tipo state-space; el fichero publicado es una calibracion SketchSSM, no pesos |
| Parametros totales | No disponible (el repositorio ocupa 0.0 GB y no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la calibracion se recolecto con pesos BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (y la del modelo base `inclusionAI/Ling-3.0-tiny-base`) |
| Formato de pesos | `calibration.pt` (torch.load con `weights_only=True`); campo `omega` en float32 con forma (18, 16, 60, 128); sin pesos del modelo |

## Arquitectura y entrenamiento

El fichero de calibracion describe el esquema SketchSSM aplicado a las capas recurrentes de Ling 3.0 Tiny Base: 18 capas recurrentes, 16 cabezas de estado por capa, dimensiones K/V de 128/128, 16 grupos de base por capa, ventana W = 16, factor de borrado activado y tope de rango de asignacion de 60. La base `omega` se almacena en float32 con forma (18, 16, 60, 128) y el fichero pesa 8.991.429 bytes.

La calibracion se genero con el pipeline publico del repositorio SketchSSM (release 0.1.15) y el fichero `collect.yaml` del repositorio, mediante los comandos `calibrate`, `package` y `manifest`. El paso `package` reasigna cada rango medio configurado a partir del contenido empaquetado y falla si alguna tabla no coincide con la del bundle. Los rangos medios verificados son 2, 4, 8 y 16, con 0 cabezas densas y 288 en sketch para los tres primeros, y 6 densas y 282 en sketch para el rango medio 16. `manifest.json` incluye el SHA-256 de `calibration.pt` y estos resultados.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas del modelo base: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales del fichero: exportacion de frames SketchSSM para un rango medio dado, derivacion de tablas de rango por cabeza y carga directa en vLLM con el flag `--sketchssm`.
- Verificacion de integridad mediante `manifest.json` (SHA-256 de `calibration.pt`).

## Casos de uso

- Despliegue de Ling 3.0 Tiny Base con atencion lineal acelerada en vLLM: servir el modelo con `--sketchssm SketchSSM/Ling-3.0-tiny-base-BF16 --sketchssm-mean-rank 8 --mamba-ssm-cache-dtype float32` para reducir el coste de las capas recurrentes manteniendo la fidelidad de los estados.
- Exportacion offline de frames para un rango medio concreto: descargar `calibration.pt` y ejecutar `python -m sketchssm.calibration export --calibration calibration/calibration.pt --mean-rank 8 --out frames.pt`, util para integrar SketchSSM en pipelines propios fuera de vLLM.
- Evaluacion de compromiso precision-coste: comparar rangos medios 2, 4, 8 y 16 (con 0 o 6 cabezas densas segun el caso) para elegir el punto de operacion segun la latencia y la calidad exigidas.
- Reproducibilidad de experimentos: usar `manifest.json` y el SHA-256 de `calibration.pt` para verificar que la calibracion corresponde exactamente a la revision `bab7297fa02713af237e378bf21107718b8e0e1a` del modelo base en BF16.
- Integracion en un pipeline de investigacion sobre state-space models: emplear la base `omega` y las puntuaciones de asignacion Full-Gram como material de estudio para analizar la distribucion de rangos por cabeza en las 18 capas recurrentes.
- Auditoria de despliegue: comprobar que el fichero de calibracion no contiene pesos del modelo (solo base y puntuaciones) antes de distribuirlo en entornos con requisitos de trazabilidad de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el fichero de calibracion pesa 8.991.429 bytes y no incluye pesos, por lo que la VRAM depende del modelo base Ling 3.0 Tiny Base en BF16.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`) y el paquete `sketchssm` (release 0.1.15) para exportar frames.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchSSM/Ling-3.0-tiny-base-BF16 (calibracion) | No disponible (sin pesos) | No disponible | No disponible | Apache 2.0 + licencia del modelo base | Hugging Face, 0 descargas, 0 likes |
| inclusionAI/Ling-3.0-tiny-base | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otros ficheros de calibracion SketchSSM | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El fichero no contiene pesos del modelo: no es desplegable por si solo y requiere `inclusionAI/Ling-3.0-tiny-base`.
- La calibracion depende de los pesos concretos: debe usarse con la revision `bab7297fa02713af237e378bf21107718b8e0e1a` en BF16; para otra precision o checkpoint hay que recalibrar.
- Solo se han verificado los rangos medios 2, 4, 8 y 16; otros rangos se asignan con la misma regla pero no estan verificados en el manifiesto.
- Licencia doble: Apache 2.0 para la calibracion y la licencia del modelo base para el uso derivado; hay que revisar ambas antes de uso comercial.
- El repositorio ocupa 0.0 GB y registra 0 descargas y 0 likes, lo que indica un artefacto muy reciente o poco validado por la comunidad.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base en la informacion proporcionada.
- El uso en produccion exige `--trust-remote-code` en vLLM, con la superficie de riesgo que ello implica.

## Enlaces

- Hugging Face: https://huggingface.co/SketchSSM/Ling-3.0-tiny-base-BF16
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny-base
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guia de calibracion: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
