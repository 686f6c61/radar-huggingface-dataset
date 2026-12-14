# raess1/Slipstream-Qwen3.5-2B

## Resumen

Slipstream-Qwen3.5-2B es un paquete de pesos del modelo Qwen3.5-2B, desarrollado por el usuario raess1, reencodeado en el formato propietario que consume Slipstream, un motor de inferencia escrito directamente contra la GPU con kernels CUDA y sin framework en la ruta crítica. No se trata de un modelo nuevo ni de un fine-tune: es el mismo Qwen3.5-2B, pero cuantizado a 3,5 bits por peso mediante codificación trellis y almacenado en el orden exacto en que un paso de decodificación lo lee, de modo que cada stream se recorre una sola vez por token.

El problema que aborda es el de la eficiencia de memoria y ancho de banda en inferencia: el pack principal de matrices trellis ocupa 828 MB, frente a los 945 MB que ocuparían 4 bits de la misma codificación, y el conjunto completo de archivos ronda los 2,1 GB. Según la model card, medido sobre 288 posiciones de sus propias continuaciones greedy, el pack s3p5h presenta una divergencia KL de 0,0485 (mediana 0,0253) y coincide con el siguiente token del modelo en float el 91,3 % de las veces, frente al 0,0769 y 89,6 % de la cuantización MLX de 4 bits de la que deriva.

Es relevante ahora porque demuestra una vía alternativa a los formatos estándar (GGUF, safetensors, MLX): un formato empaquetado a medida para un motor concreto, con verificación bit a bit mediante SHA-256 y una promesa de reproducibilidad en cualquier tarjeta que ejecute los mismos kernels. La contrapartida es que estos pesos no son cargables por transformers, MLX, llama.cpp ni ningún otro runtime, y que el motor que los lee no está cubierto por la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-2B); pesos reencodeados en formato Slipstream con matrices trellis-coded |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis-coded a 3,5 bits por peso (pack principal); copia 4-bit de todas las matrices en weights.bin; cabezal de salida opcional a 2 bits y a 1 bit por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); el motor Slipstream no está cubierto por esta licencia |
| Formato de pesos | Formato propietario Slipstream: weights.bin, q-s3p5h.bin, tok.bin, chead-4.bin, chead-2.bin, mtp.bin (no compatible con safetensors, GGUF ni MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer de 2B parámetros entrenado por el equipo de Qwen. Este repositorio no entrena ni afina nada: parte de una cuantización MLX de 4 bits del modelo original y la reencodea al formato Slipstream. La innovación técnica está en la codificación: las matrices se codifican con trellis a 3,5 bits por peso, se almacenan transpuestas y en el orden en que las lee un paso de decodificación, de forma que los hilos de un warp leen direcciones adyacentes y el stream completo se recorre exactamente una vez por token.

La codificación no usa datos de calibración para la búsqueda trellis; las escalas se ajustan por grupo de columnas rotadas. El pack incluye además un cabezal draft (mtp.bin, 34 MB) para decodificación especulativa de dos tokens por pasada, y copias gruesas opcionales del cabezal de salida a 2 y 1 bit por peso. El motor exige instrucciones Ampere (mma.m16n8k32 para matrices cuantizadas, mma.m16n8k16.bf16 para atención) y 96 KB de memoria compartida por bloque, por lo que requiere sm_80 o superior; Turing (sm_75) no puede compilarlo.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3.5-2B; las capacidades concretas del modelo base no se detallan en la información disponible.
- Decodificación especulativa opcional de dos tokens por pasada mediante el cabezal draft incluido (mtp.bin).
- Cabezal de salida con versiones de precisión reducida (2 y 1 bit por peso) para ajustar el equilibrio entre velocidad y calidad.
- Inferencia servida vía servidor HTTP propio del motor, con tablas de tokenizer empaquetadas en tok.bin.
- Verificación de corrección bit a bit: la salida de bench/portable-check.txt debe dar 42 filas de 248.320 float32 con SHA-256 FBA0FC301283F65516A712893784F23C2EB357487EAA5DFDB0C84CC5034BBA5D.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de inferencia de baja latencia en GPU Ampere o superior: el formato está diseñado para que cada token recorra el stream una sola vez, lo que lo hace adecuado para servicios donde el ancho de banda de memoria es el cuello de botella y se busca minimizar el tráfico por paso de decodificación.
- Investigación sobre formatos de cuantización: el repositorio documenta en bench/results/ todo lo probado y rechazado, incluidas las métricas de divergencia KL y acuerdo de siguiente token, lo que lo convierte en material de referencia para estudiar codificación trellis aplicada a pesos de LLM.
- Validación de portabilidad entre tarjetas: el check bit a bit con SHA-256 permite verificar que una GPU nueva (dentro de sm_80 o superior) computa exactamente lo mismo que la tarjeta de referencia antes de desplegar en producción.
- Evaluación de decodificación especulativa: el cabezal draft de 34 MB permite experimentar con dos tokens por pasada en un modelo de 2B, un escenario controlado para medir la ganancia de throughput frente a la decodificación estándar.
- Prototipado de motores de inferencia propios: al no depender de transformers ni de llama.cpp, sirve como caso de estudio de un motor CUDA minimalista con un grafo CUDA por paso de decodificación.
- Ajuste de precisión del cabezal de salida: las copias a 2 y 1 bit por peso permiten medir el impacto en calidad de reducir la capa de salida, útil para decidir dónde recortar memoria en despliegues con VRAM limitada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad de la cuantización frente al modelo en float, medidas sobre 288 posiciones de sus propias continuaciones greedy:

| Metrica | s3p5h (este pack) | MLX 4-bit (origen) |
|---|---|---|
| Divergencia KL | 0,0485 | 0,0769 |
| Divergencia KL (mediana) | 0,0253 | no disponible |
| Acuerdo con siguiente token del modelo float | 91,3 % | 89,6 % |
| Tamano de las matrices cuantizadas | 828 MB | 945 MB (a 4 bits de la misma codificación) |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 2,1 GB; el pack mínimo necesario para inferencia incluye weights.bin (1,06 GB) y q-s3p5h.bin (828 MB), más tok.bin (6 MB). Los archivos opcionales (chead-4.bin 128 MB, chead-2.bin 65 MB, mtp.bin 34 MB) se suman si se usan.
- GPU: requiere sm_80 o superior (Ampere en adelante). Turing (sm_75) no puede compilar el motor. La compilación de ejemplo usa -arch=sm_86.
- Memoria compartida: el motor solicita 96 KB por bloque, un requisito a verificar en la tarjeta objetivo.
- Cabe en GPU de consumo: sí, por tamaño de pesos, en cualquier tarjeta Ampere o superior con al menos ~2 GB de VRAM libre para el pack completo; la compilación debe apuntar a la arquitectura correcta.
- Opciones de despliegue: exclusivamente el motor Slipstream (github.com/robinandreeklund-collab/Slipstreams), compilado con nvcc -O3 -std=c++17. No es compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni MLX.
- Latencia y throughput: no disponibles en la información proporcionada; el repositorio incluye RUNNING-ON-ANOTHER-CARD.md con instrucciones para medir y ajustar parámetros en una tarjeta distinta a la de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad de runtime |
|---|---|---|---|---|---|
| Slipstream-Qwen3.5-2B | 2B | no disponible | Trellis 3,5 bits | Apache 2.0 (pesos) | Solo motor Slipstream |
| Qwen/Qwen3.5-2B (original) | 2B | no disponible | Float / bf16 | Apache 2.0 | transformers, vLLM, TGI, etc. |
| Cuantizacion MLX 4-bit de Qwen3.5-2B (origen de este pack) | 2B | no disponible | 4 bits | Apache 2.0 | MLX |

La comparación relevante es de formato y fidelidad, no de capacidad: este pack ofrece 828 MB frente a 945 MB del MLX 4-bit del que deriva, con menor divergencia KL (0,0485 frente a 0,0769) y mayor acuerdo de siguiente token (91,3 % frente a 89,6 %), a cambio de quedar atado a un único motor sin licencia de uso concedida.

## Limitaciones y advertencias

- Los pesos no son cargables por transformers, MLX, llama.cpp ni ningún otro runtime; solo funcionan con el motor Slipstream.
- El motor Slipstream no está cubierto por la licencia Apache 2.0 de los pesos: la model card indica que se publica para lectura y que no se concede licencia sobre él, lo que impide su uso comercial o de producción sin autorización del autor.
- Requiere sm_80 o superior; no funciona en Turing ni en arquitecturas anteriores.
- La licencia Apache 2.0 cubre los pesos derivados de Qwen3.5-2B, pero el uso comercial queda condicionado por la licencia del motor, no por la de los pesos.
- La fidelidad medida (91,3 % de acuerdo de siguiente token) implica que aproximadamente 1 de cada 11 tokens difiere del modelo en float; en tareas sensibles a la precisión esto puede acumularse.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación ni longitud de contexto en la documentación disponible; deben evaluarse sobre el modelo base Qwen3.5-2B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.
- La reproducibilidad bit a bit está garantizada solo para tarjetas que ejecuten los mismos kernels; cambios de arquitectura o de compilador pueden alterar los resultados y deben validarse con el SHA-256 indicado.

## Enlaces

- Hugging Face: https://huggingface.co/raess1/Slipstream-Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Motor Slipstream: https://github.com/robinandreeklund-collab/Slipstreams
