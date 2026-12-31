# SketchSSM/Ornith-1.5-9B-BF16

## Resumen

SketchSSM/Ornith-1.5-9B-BF16 es un fichero de calibracion portable para la libreria SketchSSM aplicado al modelo ornith-ai/Ornith-1.5-9B, un modelo de 9.000 millones de parametros con arquitectura de espacio de estados (state-space model) basada en Gated DeltaNet. Lo publica el usuario SketchSSM y no contiene pesos del modelo: incluye la base de sketches compartida por grupos, las puntuaciones de asignacion Full-Gram que permiten derivar las tablas de rango por cabeza y los frames ordenados para un rango medio dado, ademas del indice de capas recurrentes calibradas.

Su relevancia radica en que habilita la compresion selectiva de las cabezas de estado recurrentes del modelo mediante la tecnica SketchSSM, reduciendo el coste de memoria y computo de la inferencia sin reentrenar. El fichero se genero con pesos en BF16 de la revision `489cb97981b8654bcfcf30ce1f94ed1b62e07b53` del modelo base y esta pensado para integrarse en vLLM mediante el flag `--sketchssm` o en el paquete Python de SketchSSM para exportar frames.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model con Gated DeltaNet (modelo base Ornith 1.5 9B) |
| Parametros totales | 9B (modelo base); el fichero de calibracion no contiene pesos |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos del modelo base usados para calibrar); el fichero de calibracion es float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta tambien a la licencia del modelo base) |
| Formato de pesos | `calibration.pt` (PyTorch, cargable con `torch.load(..., weights_only=True)`); tamano 15.824.325 bytes |

## Arquitectura y entrenamiento

El modelo base Ornith 1.5 9B emplea una arquitectura de espacio de estados con Gated DeltaNet. Segun los metadatos del fichero de calibracion, el modelo tiene 24 capas recurrentes (indices 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22, 24, 25, 26, 28, 29 y 30), con 32 cabezas de estado por capa, dimension de clave K = 128 y dimension de valor V = 128. La calibracion agrupa las cabezas en 16 grupos de base por capa, con ventana W = 16 y factor de borrado activado, y un tope de rango de asignacion de 60.

El fichero `calibration.pt` se genero con el pipeline publico de calibracion de SketchSSM (release 0.1.15) usando la configuracion `collect.yaml` del repositorio y pesos BF16 del checkpoint base. Incluye la base `omega` en float32 con forma (24, 16, 78, 128). El proceso `package` reasigna cada rango medio configurado a partir del contenido empaquetado y falla si alguna tabla no coincide con la del bundle, lo que garantiza la consistencia de los datos derivados. No se dispone de informacion sobre los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- El fichero no es un modelo generativo: es un artefacto de calibracion que habilita la compresion de cabezas recurrentes del modelo base Ornith 1.5 9B.
- Permite derivar tablas de rango por cabeza y frames ordenados para cualquier rango medio solicitado (rangos verificados: 2, 4, 8 y 16).
- Integracion con vLLM mediante `--sketchssm` y `--sketchssm-mean-rank`, con asignacion de rangos al cargar el modelo.
- Exportacion de frames con el paquete SketchSSM (`python -m sketchssm.calibration export`).
- Verificacion de integridad mediante `manifest.json` con hashes SHA-256 de `calibration.pt` y de los resultados de los rangos verificados.
- Las capacidades de generacion de texto, razonamiento, codigo, tool calling o multilingues dependen exclusivamente del modelo base ornith-ai/Ornith-1.5-9B y no se detallan en la informacion disponible.

## Casos de uso

- Despliegue comprimido en vLLM: servir Ornith 1.5 9B con `vllm serve ornith-ai/Ornith-1.5-9B --sketchssm SketchSSM/Ornith-1.5-9B-BF16 --sketchssm-mean-rank 8 --mamba-ssm-cache-dtype float32` para reducir la huella de memoria de las capas recurrentes manteniendo la calidad del modelo base.
- Ajuste de compromiso calidad/memoria en produccion: elegir entre los rangos medios verificados (2, 4, 8 y 16) segun la VRAM disponible, sabiendo que con rango 2 se mantienen 768 cabezas en modo sketch y ninguna densa, mientras que con rango 16 hay 42 cabezas densas y 726 en sketch.
- Exportacion offline de frames para pipelines propios: descargar `calibration.pt` con `hf download` y ejecutar `sketchssm.calibration export --mean-rank N` para obtener un `frames.pt` que alimente un runtime personalizado.
- Reproducibilidad y auditoria: usar `manifest.json` para verificar los SHA-256 de la calibracion y de las tablas derivadas en un entorno de CI antes de desplegar el modelo.
- Investigacion en compresion de SSM: emplear el fichero como referencia para estudiar la asignacion de rangos por cabeza en modelos Gated DeltaNet y comparar con otras tecnicas de compresion.
- Recalibracion para otros checkpoints: el pipeline documentado (`calibrate`, `package`, `manifest`) permite regenerar la calibracion si se cambia de precision o de revision del modelo base, evitando usar una calibracion incompatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento verificable es la tabla de rangos medios con el numero de cabezas densas y en modo sketch:

| Rango medio | Cabezas densas | Cabezas sketch |
|---|---|---|
| 2 | 0 | 768 |
| 4 | 2 | 766 |
| 8 | 7 | 761 |
| 16 | 42 | 726 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Ornith 1.5 9B y del rango medio elegido.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con soporte SketchSSM (`--sketchssm`, `--sketchssm-mean-rank`, `--mamba-ssm-cache-dtype float32`) y el paquete Python SketchSSM para exportar frames.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento del modelo base.

## Limitaciones y advertencias

- El fichero no contiene pesos del modelo: no puede usarse por si solo para inferencia; requiere el checkpoint ornith-ai/Ornith-1.5-9B.
- La base y las puntuaciones de asignacion dependen de los pesos: debe usarse exactamente con la revision `489cb97981b8654bcfcf30ce1f94ed1b62e07b53` en BF16. Para otra precision o checkpoint hay que recalibrar.
- La licencia Apache 2.0 del fichero se complementa con la licencia del modelo base, que debe respetarse tambien.
- Solo se han verificado los rangos medios 2, 4, 8 y 16; otros rangos se asignan con la misma regla pero no constan como verificados en la informacion disponible.
- No hay datos sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base en la informacion proporcionada.
- El repositorio figura con 0 descargas y 0 likes y un tamano de repo de 0.0 GB en los metadatos de Hugging Face, lo que sugiere un artefacto recien publicado y sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SketchSSM/Ornith-1.5-9B-BF16
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio SketchSSM: https://github.com/SNU-ARC/SketchSSM
- Guia de calibracion portable: https://github.com/SNU-ARC/SketchSSM/tree/main/sketchssm/calibration#portable-calibration-file
