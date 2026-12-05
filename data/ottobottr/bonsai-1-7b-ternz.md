# OttObottr/Bonsai-1.7B-ternz

## Resumen

Bonsai-1.7B-ternz es un repositorio que contiene principalmente una herramienta de compresión sin pérdidas (`ternz`) junto con un checkpoint del modelo Ternary-Bonsai-1.7B de PrismML ya comprimido en formato `.tz`. No se trata de un modelo de lenguaje nuevo, sino de un archivo que empaqueta los pesos ternarios del modelo base en un contenedor propietario (`TERNZ4`) que reduce el tamaño del GGUF original en un 26,47 % y permite restaurarlo byte a byte.

El modelo subyacente, Ternary-Bonsai-1.7B, es una versión ternaria (pesos en {-1, 0, +1}, también llamada 1.58-bit) derivada de Qwen3-1.7B de Alibaba Cloud, creada por Prism ML mediante su técnica Bonsai. El checkpoint incluido usa cuantización `Q2_0` con grupo de 64, lo que da un GGUF de 490.163.968 bytes que se comprime a 360.394.737 bytes con la etapa de firma de baja categoría activada.

La relevancia de este repositorio es logística más que algorítmica: demuestra que los checkpoints ternarios en GGUF admiten compresión adicional sin pérdida, algo útil para distribuir modelos pequeños en entornos con ancho de banda limitado. El autor es OttObottr y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B), pesos ternarios {-1, 0, +1} |
| Parametros totales | 1,7 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Ternaria 1.58-bit; GGUF en `I2_S`, `Q2_0`, `PQ2_0`, `TQ1_0`, `TQ2_0`, `PTQ1_0`, mas tensores auxiliares F16/BF16/F32/Q4_K/Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (comprimido en `.tz`, restaurable byte a byte) |

## Arquitectura y entrenamiento

El checkpoint contenido es Ternary-Bonsai-1.7B, una destilación ternaria de Qwen3-1.7B realizada por Prism ML con su método Bonsai. Los pesos se almacenan en {-1, 0, +1}, lo que reduce drásticamente el coste de almacenamiento y permite inferencia con operaciones de suma y comparación en lugar de multiplicaciones. El GGUF incluido usa `Q2_0` con grupo de 64 y contiene tensores auxiliares en F16/BF16/F32/Q4_K/Q6_K para las partes que no toleran la ternarización.

El repositorio en sí no entrena ningún modelo: aporta `ternz.rs`, un codificador/decodificador en Rust de un solo archivo y sin dependencias, que empaqueta los pesos ternarios con una etapa opcional de firma de baja categoría (`--sign`) y garantiza reconstrucción byte a byte (verificada por SHA-256). El GGUF original tiene hash `6d0ecb3d...e5c91` y el archivo `.tz` tiene hash `34dd1a08...89988`. La descompresión opera en memoria acotada y admite entrada/salida por stdin/stdout.

## Capacidades

- Generación de texto y razonamiento básico heredados de Qwen3-1.7B (capacidades del modelo subyacente, no documentadas en este repositorio).
- Compresión sin pérdida de checkpoints ternarios en GGUF: empaquetado y restauración byte a byte.
- Soporte de múltiples esquemas de cuantización ternaria (`I2_S`, `Q2_0`, `PQ2_0`, `TQ1_0`, `TQ2_0`, `PTQ1_0`) y de tensores auxiliares en F16/BF16/F32/Q4_K/Q6_K.
- Etapa opcional de firma de baja categoría (`--sign`) para mejorar la relación de compresión.
- Streaming por stdin/stdout y descompresión en memoria acotada.
- No se documentan en este repositorio capacidades de tool calling, agentes, visión ni audio del modelo subyacente.

## Casos de uso

- Distribución de checkpoints ternarios en entornos con ancho de banda limitado: empaquetar el GGUF con `ternz pack --sign` reduce el tamaño un 26,47 %, lo que facilita la descarga y el almacenamiento en registros internos.
- Verificación de integridad de pesos: el flujo `unpack` + `cmp` o la comprobación SHA-256 permiten confirmar que el checkpoint restaurado es idéntico al original de PrismML.
- Archivado a largo plazo de modelos ternarios: el formato `.tz` conserva los pesos sin pérdidas y con una huella menor que el GGUF, adecuado para repositorios de artefactos.
- Integración en pipelines de CI/CD: al ser un binario Rust sin dependencias, `ternz` se puede compilar con `rustc -O` y ejecutar en cualquier etapa de un pipeline para empaquetar o restaurar artefactos.
- Inferencia local de un modelo de 1,7B en hardware modesto: tras restaurar el GGUF, se puede ejecutar con `llama-cli` de llama.cpp en CPU o GPU de gama baja.
- Investigación sobre cuantización ternaria: el repositorio sirve como referencia práctica de cómo se almacenan y comprimen pesos 1.58-bit en GGUF, útil para estudiar formatos y técnicas de compresión.
- Empaquetado de otros checkpoints ternarios propios: la herramienta acepta cualquier GGUF con los esquemas soportados, no solo el Bonsai incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento publicados son de compresión:

| Metrica | Valor |
|---|---|
| GGUF original (Ternary-Bonsai-1.7B, Q2_0 g64) | 490.163.968 bytes |
| Archivo `bonsai_1_7b_g64.tz` | 360.394.737 bytes |
| Reduccion | -26,47 % |
| SHA-256 GGUF original | `6d0ecb3d9055969b5cde332b6fdb60e67ed3599e9f73e56b977731e1467e5c91` |
| SHA-256 archivo `.tz` | `34dd1a08c34a9880b7ead3b5fc0cac59ba58eeb0c5f8993ec8896ee3b4689988` |

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF ternario de 1,7B ocupa unos 490 MB en disco; en memoria, con overhead de llama.cpp, se puede ejecutar con aproximadamente 1-2 GB de RAM/VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior ofrece margen holgado. Para despliegue en servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), y por extensión Ollama o cualquier frontend compatible con GGUF. vLLM y TGI no están documentados para este checkpoint ternario en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-1.7B-ternz (este repo) | 1,7B | no disponible | Ternaria 1.58-bit + `.tz` | Apache 2.0 | Hugging Face |
| Ternary-Bonsai-1.7B (PrismML) | 1,7B | no disponible | Ternaria 1.58-bit (GGUF) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (Alibaba Cloud) | 1,7B | no disponible | FP16/BF16 y cuantizaciones estándar | Apache 2.0 | Hugging Face |

La diferencia principal frente a Ternary-Bonsai-1.7B es el empaquetado `.tz`, que añade compresión sin pérdida. Frente a Qwen3-1.7B, la versión ternaria reduce el tamaño de los pesos a costa de posibles pérdidas de calidad no documentadas en este repositorio. No se dispone de datos de benchmarks para comparar rendimiento entre los tres.

## Limitaciones y advertencias

- Este repositorio no es un modelo entrenado: es una herramienta de compresión más un checkpoint empaquetado. Las capacidades reales dependen del modelo base Ternary-Bonsai-1.7B.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo subyacente en la información disponible.
- La compresión `.tz` es sin pérdida, pero el proceso de ternarización original de PrismML sí puede degradar la calidad respecto a Qwen3-1.7B; no se aportan métricas al respecto.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar `LICENSE` y `NOTICE` en cualquier redistribución, incluyendo la atribución a PrismML, Qwen3 y Alibaba Cloud.
- El formato `.tz` es propietario de este repositorio; para usar el modelo hay que restaurar primero el GGUF con `ternz unpack`.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validación comunitaria.
- No se especifican idiomas soportados ni longitud de contexto del modelo base en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OttObottr/Bonsai-1.7B-ternz
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-1.7B-gguf
- Modelo original Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs o demos adicionales en la información proporcionada.
