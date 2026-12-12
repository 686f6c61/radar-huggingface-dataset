# Rin1101/ReBF-Converter

## Resumen

ReBF-Converter es la herramienta de conversión del formato ReBF, un formato de empaquetado y motor de inferencia sin pérdidas diseñado para ejecutar modelos de mezcla de expertos (MoE) en precisión completa más allá de los límites de memoria convencionales. Lo desarrolla Rin1101 y se publica bajo licencia Apache-2.0. El conversor toma un checkpoint original en BF16 y produce un paquete ReBF en el que cada peso se conserva bit a bit, sin cuantización ni datos de calibración, y sin necesidad de GPU.

La idea central es que un peso BF16 en estos checkpoints no transporta realmente dieciséis bits de información, sino aproximadamente 10,48 bits, de modo que los mismos valores caben en 11,2-11,4 bits por peso sin pérdida alguna. El conversor empaqueta las matrices de los expertos (que constituyen casi todo el modelo) y copia el resto byte a byte. En el caso de Qwen3-Next-80B-A3B, un checkpoint de 162,68 GB se convierte en un paquete de 120,16 GB.

Es relevante ahora porque propone un cambio de enfoque: en lugar de preguntarse cuántos bits se pueden descartar (cuantización), plantea cuánta memoria necesitan realmente los bits originales. El proyecto se encuentra en estado de código de investigación (fecha de referencia 2026-12-11), solo admite modelos MoE y el conversor funciona únicamente con NumPy sobre macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Formato de empaquetado y motor de inferencia para modelos MoE; el conversor en sí es una herramienta en Python sobre NumPy |
| Parametros totales | No aplica (es un conversor, no un modelo); modelos tratados: Qwen3-Next-80B-A3B, Qwen4-35B-A3B, Gemma-4-26B-A4B |
| Parametros activos | No aplica (los modelos tratados son MoE, p. ej. A3B y A4B) |
| Longitud de contexto | No disponible (depende del modelo convertido) |
| Tipos de cuantizacion | Sin cuantización; empaquetado sin pérdidas a 11,2-11,4 bits por peso de experto (y 10,515 bits en un códec alternativo que requiere decodificación valor a valor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete ReBF (especificado en `SPEC.md`); entrada en BF16 (safetensors del Hub) |

## Arquitectura y entrenamiento

ReBF no es un modelo entrenado, sino un formato y un conversor. El conversor identifica las matrices de pesos de los expertos dentro del checkpoint y las reempaqueta con un códec sin pérdidas que explota la distribución real de los valores BF16: mide que cada peso transporta unos 10,48 bits de información y utiliza un diseño de 11,2-11,4 bits que la GPU puede leer directamente sin desempaquetar. Un códec alternativo alcanza 10,515 bits decodificados bit a bit, un 0,3 % por encima de la entropía, pero exige decodificar valor a valor. También mide que los pesos vecinos apenas aportan información entre sí (como máximo 0,009 bits), lo que justifica tratar cada peso de forma casi independiente.

El conversor reconoce dos disposiciones de expertos: un tensor por experto (`model.layers.L.mlp.experts.E.{gate_proj,up_proj,down_proj}.weight`) y un tensor por capa (`...layers.L[.mlp].experts.{gate_up_proj,down_proj}`). Cualquier otro diseño requiere añadir los nombres en `convert_hf.py`. Todo lo que no es peso de experto se copia sin cambios; opcionalmente, con `--dense`, también se empaquetan las matrices de atención y de embedding (12,04 bits por peso en el caso de Gemma). La verificación se realiza comparando cada matriz de experto con los digests de sus bytes originales o con los tensores originales bit a bit. El proceso de conversión no necesita GPU: en un Apple M5 Pro, Gemma tardó 3 min 52 s.

## Capacidades

- Conversión sin pérdidas de checkpoints BF16 de modelos MoE a paquetes ReBF, con verificación bit a bit de los pesos de los expertos.
- Reducción de tamaño del paquete: 162,68 GB a 120,16 GB en Qwen3-Next-80B-A3B (73,9 %), 113,65 GB a 94,38 GB en Qwen4-35B-A3B (83,0 %) y 51,64 GB a 36,82 GB en Gemma-4-26B-A4B.
- Empaquetado opcional de matrices densas (atención y embedding) mediante el flag `--dense`.
- Descarga desde el Hub de un archivo original a la vez, con comprobación SHA-256, uso y borrado, de modo que el checkpoint completo nunca reside en disco.
- Funcionamiento solo con Python 3.11 o superior y NumPy, sin GPU.
- Soporte de dos disposiciones de expertos por nombre de tensor; ampliable editando `convert_hf.py`.
- Verificación de equivalencia de pesos independiente del diseño físico del contenedor: distintas rutas de conversión pueden producir archivos con SHA-256 distinto pero tensores idénticos byte a byte.

## Casos de uso

- Ejecución de modelos MoE de gran tamaño en hardware con memoria limitada: el paquete ReBF reduce el espacio en disco y permite que el motor de inferencia mantenga en memoria solo la parte del modelo que toca cada token, dejando el resto en disco. Es adecuado para servir Qwen3-Next-80B-A3B en máquinas que no podrían alojar los 162,68 GB originales.
- Distribución de checkpoints con menor ancho de banda: publicar un paquete de 120,16 GB en lugar de 162,68 GB reduce la transferencia aproximadamente un 26 % sin alterar ningún peso, lo que resulta útil para equipos que replican modelos entre regiones o clústeres.
- Archivado y versionado de modelos con integridad verificable: la comprobación bit a bit de las 117.710 matrices de expertos en tres modelos permite almacenar paquetes con garantías de que los pesos son exactamente los originales.
- Investigación en formatos de compresión sin pérdidas: el conversor y `SPEC.md` sirven como base reproducible para estudiar codificación de pesos BF16, medir entropía y comparar layouts de 11,2-11,4 bits frente al códec de 10,515 bits.
- Preparación de paquetes para motores de inferencia en Apple Silicon y NVIDIA: el conversor genera los artefactos que consumen ReBF (Apple Silicon) y ReBF-CUDA (preview para NVIDIA), de modo que un equipo puede preparar los paquetes en un portátil y desplegarlos después en el servidor.
- Conversión en entornos sin GPU: al funcionar solo con NumPy sobre macOS, permite preparar paquetes en estaciones de trabajo o portátiles sin acelerador, como demuestra la conversión de Gemma en 3 min 52 s en un M5 Pro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de inferencia en la información disponible. Los datos medidos que sí se aportan son de conversión y verificación:

| Modelo | Original | Paquete | Bits por peso de experto | Verificación |
|---|---|---|---|---|
| Qwen3-Next-80B-A3B-Instruct | 162,68 GB | 120,16 GB (73,9 %) | 11,37 (154,62 GB a 109,85 GB) | 75.264 matrices de experto contra los digests de sus bytes originales |
| Qwen4-35B-A3B | 113,65 GB | 94,38 GB (83,0 %) | 11,21 (64,42 GB a 45,13 GB) | 30.720 matrices de experto contra los tensores originales, bit a bit |
| Gemma-4-26B-A4B | 51,64 GB | 36,82 GB | 11,23 (45,68 GB a 32,07 GB) | 11.726 matrices contra los tensores originales, bit a bit |

En Qwen4, 49 GB de los 94,38 GB del paquete corresponden a partes no expertas copiadas sin cambios (41 GB de ellos tablas de búsqueda), lo que explica su menor reducción relativa. El códec alternativo alcanza 10,515 bits decodificados bit a bit, un 0,3 % por encima de la entropía.

## Requisitos de hardware

- Conversión: CPU únicamente, Python 3.11 o superior y NumPy; no requiere GPU. Probado solo en macOS.
- Espacio en disco: el paquete de salida ocupa entre el 71 % y el 83 % del checkpoint original según el modelo; con `install.py` se descarga un archivo original a la vez, por lo que no se necesita espacio para el checkpoint completo.
- Inferencia: depende del motor. Para Apple Silicon, el motor ReBF; para NVIDIA (CUDA), ReBF-CUDA en versión preview. VRAM estimada, GPU recomendadas, latencia y throughput: no disponibles en la información proporcionada.
- No se especifican modelos de GPU concretos (A100, H100, RTX 4090) ni si los paquetes caben en GPU de consumo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye herramientas comparables de empaquetado sin pérdidas para modelos MoE ni datos de rendimiento frente a alternativas de cuantización (GPTQ, AWQ, GGUF) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo admite modelos de mezcla de expertos; un modelo sin expertos no es el objetivo de la herramienta.
- Solo reconoce dos disposiciones de expertos; cualquier otro layout requiere modificar `convert_hf.py` con los nombres de tensor correspondientes.
- Estado de código de investigación con fecha de referencia 2026-12-11; no es un producto estable para producción.
- El conversor se ha probado únicamente en macOS, aunque requiere solo Python y NumPy.
- Distintas rutas de conversión pueden generar archivos con SHA-256 diferente aunque todos los tensores sean idénticos byte a byte; el autor anuncia que se corregirá en una versión futura. Las descargas directas de una misma revisión publicada sí deben coincidir con los checksums SHA-256 a nivel de archivo.
- Que un paquete pueda ejecutarse depende del motor, no del conversor; el loader de ReBF solo conoce ciertos modelos.
- El códec de 10,515 bits no se usa en los paquetes estándar porque exige decodificar valor a valor; los paquetes emplean el layout de 11,2-11,4 bits legible directamente por la GPU.
- Licencia Apache-2.0: permite uso comercial, pero el estado de investigación y la falta de benchmarks de inferencia aconsejan validar antes de desplegar.
- No hay información sobre sesgos, alucinación o cobertura de idiomas, ya que el conversor no es un modelo generativo.

## Enlaces

- Repositorio del conversor: https://huggingface.co/Rin1101/ReBF-Converter
- Repositorio principal ReBF: https://huggingface.co/Rin1101/ReBF
- Preview para NVIDIA (CUDA): https://huggingface.co/Rin1101/ReBF-CUDA
- Paquete Qwen3-Next-80B-A3B-Instruct-ReBF: https://huggingface.co/Rin1101/Qwen3-Next-80B-A3B-Instruct-ReBF
- Paquete Qwen4-35B-A3B-ReBF: https://huggingface.co/Rin1101/Qwen4-35B-A3B-ReBF
- Figura de tamaños de paquete: https://huggingface.co/Rin1101/ReBF/resolve/main/figures/package-size.png
