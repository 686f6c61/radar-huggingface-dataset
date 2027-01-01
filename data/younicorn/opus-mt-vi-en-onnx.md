# Younicorn/opus-mt-vi-en-ONNX

## Resumen

`Younicorn/opus-mt-vi-en-ONNX` es una coleccion de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-vi-en`, un transformer Marian entrenado para traducir de vietnamita a ingles. Lo publica el usuario Younicorn y su aportacion principal no es el modelo en si, sino empaquetar siete precisiones distintas en un unico repositorio con pesos externos (`*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime pueda cargarlas directamente, ya sea en Python, C++, C#.

El interes practico esta en la variedad de formatos: desde `fp16` (200 MB) hasta `q8` (101 MB) y `mxfp4` (136 MB), pasando por `int8`, `int16`, `fp8` y una cuantizacion propia llamada `yd-q4sf16` de 4,5 bits de media. La model card reporta fidelidad respecto al grafo float32 de referencia (similitud coseno entre 0,976 y 1,000) y mediciones de velocidad y memoria en una RTX 4070 Ti y un Intel i7-8700K.

Es relevante porque facilita el despliegue en entornos donde no se quiere depender de PyTorch, incluido el navegador mediante onnxruntime-web 1.30 o superior con WebGPU o WASM. El modelo base es pequeno (repo de 2,5 GB por acumular todas las precisiones) y la licencia Apache 2.0 permite uso comercial sin fricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (heredada de Helsinki-NLP/opus-mt-vi-en) |
| Parametros totales | no disponible (no se indica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits medios, computo fp16), mxfp4 (4 bits, bloques de 32) |
| Idiomas soportados | vietnamita (vi) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-vi-en`, un sistema de traduccion neuronal seq2seq de la familia Marian, desarrollado en el marco del proyecto OPUS. La model card de este repositorio no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de ajuste como RLHF o DPO; esos datos corresponden a la ficha del modelo base.

La contribucion tecnica de este repositorio es la conversion a ONNX y la cuantizacion a siete precisiones, con una variante propia (`yd-q4sf16`, "Youni Dynamic") que promedia 4,5 bits y ejecuta en float16. Se descartaron las variantes que perdian calidad o no aportaban nada, y los grafos float32 de referencia no se publican. Cada componente se distribuye como `onnx/{component}_{precision}.onnx` con sus pesos en ficheros adyacentes `*.onnx_data`.

## Capacidades

- Traduccion automatica de vietnamita a ingles, tarea unica del pipeline `translation`.
- Ejecucion en ONNX Runtime desde Python, C++, C# y transformers.js.
- Ejecucion en navegador con onnxruntime-web 1.30 o superior: WebGPU (importando `onnxruntime-web/webgpu` y creando la sesion con `executionProviders: ["webgpu"]`) y WASM.
- Compatibilidad con aceleradores variados segun la precision: CUDA y TensorRT en GPU, CPU, NPU, WebNN y WASM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica de vietnamita a ingles en pipelines batch: el grafo `int8` (155 MB, 45,6 ejecuciones por segundo en CPU) ofrece un equilibrio razonable entre fidelidad (0,990) y rendimiento para procesar volumenes grandes sin GPU.
- Traduccion en el navegador de formularios o contenido de usuario: con `fp16` o `q8` y onnxruntime-web 1.30 con WebGPU o WASM, la traduccion ocurre en cliente sin enviar datos a servidores externos.
- Servicio de traduccion de baja latencia en produccion: el grafo `fp16` alcanza 35,9 ejecuciones por segundo en una RTX 4070 Ti con 1.215 MB de memoria, adecuado para atender peticiones concurrentes.
- Integracion en aplicaciones de escritorio C# o C++: el formato ONNX con pesos externos se carga directamente desde ONNX Runtime sin necesidad de embeber PyTorch.
- Procesamiento en dispositivos con NPU: las precisiones `int16` e `int8` estan pensadas para NPU, CPU, WebNN y WASM, lo que permite traducir en portatiles o moviles con acelerador neuronal.
- Despliegue con TensorRT en GPU de datacenter: `fp8` (W8A8) y `mxfp4` estan orientados a TensorRT y a GPUs que computan FP4, utiles para maximizar throughput en servidores.
- Evaluacion de calidad de cuantizaciones: el repositorio permite comparar fidelidad (coseno 0,976-1,000) y consumo de memoria entre precisiones con el mismo modelo, como referencia para decidir el formato de despliegue.

## Benchmarks y rendimiento

La model card no reporta benchmarks academicos (BLEU, MMLU, etc.). Si publica mediciones propias de fidelidad, velocidad y memoria sobre una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 200 MB | GPU, CPU, WebGPU, WASM | 1,000 | 35,9 ejecuciones/s (GPU) | 1.215 MB |
| `fp8` | 154 MB | TensorRT, CUDA | 0,997 | no disponible | no disponible |
| `int16` | 156 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| `int8` | 155 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,990 | 45,6 ejecuciones/s (CPU) | 635 MB |
| `q8` | 101 MB | CPU, WASM | 0,990 | 18,0 ejecuciones/s | 305 MB |
| `yd-q4sf16` | 152 MB | GPU, CPU, WASM | 0,991 | 37,0 ejecuciones/s (GPU) | 989 MB |
| `mxfp4` | 136 MB | TensorRT, CPU | 0,976 | no disponible | no disponible |

Notas de la model card: una "ejecucion" es una llamada a todos los componentes sobre entradas grabadas; la fidelidad es la similitud coseno con el grafo float32; la memoria es la del proceso en carga ligera; el tamano es lo que carga un programa (decoder fusionado o su pareja separada, no ambos). Para `mxfp4`, ONNX Runtime 1.29 no tiene kernel de FP4, por lo que la calidad se midio decodificando los pesos a float16, sin datos de velocidad ni memoria.

## Requisitos de hardware

- VRAM/memoria estimada: entre 305 MB (`q8`) y 1.215 MB (`fp16`) segun los datos medidos.
- GPU recomendadas: RTX 4070 Ti es el hardware de referencia; `fp8` y `mxfp4` requieren TensorRT/CUDA o GPUs con computo FP4. No se documentan pruebas en A100 o H100.
- GPU de consumo: si, cabe ampliamente en cualquier GPU consumer reciente (el grafo mas grande puede ocupar 1.215 MB de memoria); tambien funciona en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ con WebGPU o WASM, TensorRT, WebNN, NPU.
- Latencia y throughput: 35,9 ejecuciones/s en GPU con `fp16`, 37,0/s en GPU con `yd-q4sf16`, 45,6/s en CPU con `int8` y 18,0/s en CPU con `q8` (entorno de prueba: RTX 4070 Ti e i7-8700K, ONNX Runtime 1.29).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-vi-en-ONNX | no disponible | no disponible | vi, en | ONNX (7 precisiones) | Apache 2.0 | Cuantizado, sin PyTorch |
| Helsinki-NLP/opus-mt-vi-en | no disponible | no disponible | vi, en | PyTorch | Apache 2.0 | Modelo base original |
| Otras variantes ONNX de Marian | no disponible | no disponible | segun modelo | ONNX | segun modelo | No se dispone de datos verificados |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada mas alla del modelo base; la comparativa con alternativas fuera de la familia OPUS queda como no disponible.

## Limitaciones y advertencias

- Solo traduce vietnamita a ingles; no soporta direccion inversa ni otros idiomas.
- No hay datos publicados sobre sesgos, dominios de entrenamiento ni cobertura terminologica.
- Riesgo de alucinacion y errores de traduccion inherente a los sistemas NMT; no se han documentado evaluaciones de calidad (BLEU, COMET) en esta ficha.
- La cuantizacion introduce perdida de fidelidad: `mxfp4` baja a 0,976 de similitud coseno y `q8`/`int8` a 0,990; en tareas sensibles conviene validar con `fp16` o `int16`.
- `mxfp4` no tiene kernel en ONNX Runtime 1.29; su uso requiere una GPU con computo FP4 y su velocidad real no esta medida.
- En navegador, el import generico `onnxruntime-web` conserva el proveedor WebGPU antiguo y puede producir salidas incorrectas con algunos grafos `fp16`; hay que usar `onnxruntime-web/webgpu` 1.30 o superior.
- Los grafos float32 de referencia no estan publicados, lo que dificulta reproducir las mediciones de fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Helsinki-NLP/opus-mt-vi-en.

## Enlaces

- Repositorio: https://huggingface.co/Younicorn/opus-mt-vi-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-vi-en
