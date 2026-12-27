# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix es una redistribución cuantizada y empaquetada de los pesos del decodificador de texto del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el runtime tensix-runner (v0.2.0 o superior). El modelo original es un image-text-to-text de la familia GLM-4V, licenciado bajo MIT, con soporte para chino e inglés.

La publicación convierte el modelo en artefactos con formato de bloques de punto flotante propietario de Tenstorrent: `bfloat4_b` en la atención y en las proyecciones down del MLP, `bfloat8_b` en las proyecciones gate/up y en las tres primeras capas, y `bf16` en el resto, todo empaquetado en teselas Tensix dentro de la carpeta `bfp4-mix-packed/`. El repositorio ocupa 9,4 GB y prioriza la inferencia sobre hardware Tenstorrent, no sobre GPU convencional.

Su relevancia ahora es de nicho pero creciente: permite ejecutar un modelo de visión-lenguaje en hardware alternativo a NVIDIA, con datos de fidelidad de cuantización medidos (KL medio de 0,02167 y 92,8 % de Top-1 sobre 16.256 posiciones en inglés y coreano) y benchmarks de rendimiento en una sola chip Blackhole p300c. Es un proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (decodificador de texto de zai-org/GLM-4.6V-Flash, multimodal image-text-to-text; detalles internos no especificados en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks de prefill llegan a 512 tokens y los de generación a 4.096 tokens, sin que se declare el límite oficial) |
| Tipos de cuantización | `bfloat4_b` (atención y MLP down, capas 0-2 en `bfloat8_b`), `bfloat8_b` (MLP gate/up), `bf16` (resto); empaquetado en teselas Tensix |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (etiqueta del repo) empaquetados como bloques Tensix en `bfp4-mix-packed/`; desembalables a `bf16` para Transformers con `tensix_bfp.packed unpack` |
| Modelo base | zai-org/GLM-4.6V-Flash |
| Pipeline | image-text-to-text |
| Runtime requerido | tensix-runner v0.2.0 o posterior |
| Tamaño del repositorio | 9,4 GB |
| Descargas / likes | 28 / 0 |
| Fecha de creación / actualización | 2026-11-12 / 2026-12-24 |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura interna del modelo original en la model card proporcionada. Se sabe que GLM-4.6V-Flash es un modelo multimodal de tipo image-text-to-text de ZAI (zai-org), y que esta variante contiene exclusivamente los pesos del decodificador de texto y del LM head empaquetados para el backend Tensix de Tenstorrent, construidos sobre tt-metal, ttnn y tt-forge.

La innovación técnica de esta publicación es el esquema de cuantización híbrida en bloques de punto flotante: `bfloat4_b` en atención y MLP down (excepto las capas 0-2, que usan `bfloat8_b`), `bfloat8_b` en gate/up y `bf16` en el resto, con verificación cuantitativa publicada: KL medio de 0,02167 y un 92,8 % de coincidencia Top-1 sobre 16.256 posiciones de WikiText-2 y Wikipedia en coreano. No se dispone de datos sobre corpus de entrenamiento, número de tokens, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es image-text-to-text, por lo que acepta entrada de imagen y texto y produce texto.
- Procesamiento de chino e inglés como idiomas soportados explícitamente.
- Inferencia sobre hardware Tenstorrent Tensix mediante tensix-runner, con prefill y generación eager.
- Generación autoregresiva determinista demostrada: 32/32 de paridad con decodificación voraz en el benchmark publicado.
- Compatibilidad con Transformers tras desembalar los pesos empaquetados a `bf16` mediante la herramienta `tensix_bfp.packed unpack`.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido (etiquetas think), audio ni otras capacidades especiales.
- Capacidades concretas de razonamiento, código o matemáticas: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia de visión-lenguaje en aceleradores Tenstorrent: desplegar el modelo en una chip Blackhole p300c o Wormhole usando tensix-runner para pipelines de descripción de imágenes o respuesta visual a preguntas sin depender de GPU NVIDIA, aprovechando el consumo medido de 50 W y 3,931 J/token.
- Evaluación de hardware alternativo en investigación: usar el modelo como carga de referencia para medir rendimiento y eficiencia energética de la pila tt-metal/ttnn frente a soluciones sobre GPU, con métricas publicadas de pp512 (3.934 tok/s) y tg128 (11,57 tok/s).
- Integración en aplicaciones multilingües chino-inglés: tareas de análisis de imagen con salida en chino o inglés en entornos con hardware Tenstorrent ya instalado, como centros de datos de bajo consumo.
- Reempaquetado y experimentación con cuantización BFP: emplear el flujo `tensix-bfp-gptq` para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en calidad y comparar con KL y Top-1, sirviendo como plantilla para cuantizar otros modelos de la familia GLM.
- Desembalado a `bf16` para evaluación con Transformers: validar el comportamiento del modelo en un entorno estándar antes de comprometerse con el despliegue en Tensix, usando los pesos originales del repo.
- Prototipado de asistentes visuales en entornos con presupuesto energético limitado: la combinación de 50 W de consumo medido y 11,57 tok/s en generación permite desplegar demos interactivas de imagen-texto donde la potencia sea un cuello de botella.
- Benchmarking de la pila ttnn: servir como caso de prueba reproducible para validar versiones de tt-metal y tt-forge, gracias a la paridad declarada de 32/32 con decodificación voraz.

## Benchmarks y rendimiento

Calidad de cuantización (KL medio y coincidencia Top-1 sobre 16.256 posiciones en inglés y coreano: WikiText-2 y Wikipedia coreana):

| Carpeta | Precisión | Tamaño (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mix-packed/` | Atención y MLP down `bfloat4_b` (`bfloat8_b` en capas 0-2); MLP gate/up `bfloat8_b`; resto `bf16` | 9,430 | 0,02167 | 92,8 |

Rendimiento en hardware (una chip Tenstorrent Blackhole p300c, TT-QuietBox 2, TDP 180 W, batch 1, decodificación eager, ttnn 0.83.0, 32/32 paridad voraz, ruta de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-mix-packed/` | 1 | 3.934 | 11,57 | 11,58 | 50,0 | 3,931 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, con benchmark validado en una sola chip Blackhole p300c (TT-QuietBox 2, TDP 180 W). Wormhole aparece en las etiquetas y marcas del proyecto, pero no hay mediciones publicadas.
- No requiere GPU NVIDIA ni VRAM convencional; la ejecución se realiza sobre la memoria y las teselas de la chip Tensix mediante tensix-runner v0.2.0 o superior.
- El repositorio ocupa 9,4 GB, lo que da una cota superior del espacio de almacenamiento o memoria necesario para cargar `bfp4-mix-packed/`.
- Opciones de despliegue: tensix-runner (flujo principal) y, tras desembalar a `bf16`, Transformers para evaluación en GPU/CPU (requisitos concretos de esta ruta no disponibles).
- Latencia y throughput medidos en una Blackhole p300c: pp512 a 3.934 tok/s, generación a 11,57-11,58 tok/s en escenarios d0 y d4096, con un consumo de 50,0 W y 3,931 J/token.
- Almacenamiento: el comando de descarga recomienda traer solo `bfp4-mix-packed/*` con `hf download`, lo que reduce el peso descargado frente a los 9,4 GB totales del repositorio.
- No cabe en consumer GPU en su formato empaquetado Tensix; no se dispone de estimaciones de VRAM para la ruta desembalada a `bf16`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix | no disponible | no disponible | Tensix BFP empaquetado; runtime tensix-runner | MIT | Hugging Face, 28 descargas |
| zai-org/GLM-4.6V-Flash (original) | no disponible | no disponible | Pesos originales para Transformers | MIT | Hugging Face (modelo base) |
| Otros ports a Tenstorrent | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base zai-org/GLM-4.6V-Flash: misma familia y licencia MIT, pero la variante de Xylolabs está cuantizada a BFP y empaquetada para Tensix, con una pérdida de calidad documentada (KL 0,02167, Top-1 92,8 %). No se dispone de datos sobre modelos comparables cuantizados para Tenstorrent en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser una cuantización del modelo base, hereda los sesgos del original, que no se detallan.
- Riesgo de alucinación: inherente a los modelos generativos; la cuantización BFP introduce además una degradación medible del 7,2 % en la coincidencia Top-1, que puede traducirse en errores adicionales en tareas sensibles.
- Cobertura de idiomas limitada a chino e inglés; no se declara soporte de español ni de otros idiomas.
- La ventana de contexto oficial no está documentada; los benchmarks de prefill y generación se miden hasta 512 y 4.096 tokens respectivamente, pero no debe interpretarse como límite confirmado.
- Hardware muy específico: el formato de teselas Tensix no es ejecutable en GPU consumer; el uso requiere un dispositivo Tenstorrent (Blackhole validado, Wormhole sin datos) y tensix-runner v0.2.0 o superior.
- Restricciones de licencia: MIT, permisiva también para uso comercial, condicionada a mantener el aviso de copyright; los cambios se enumeran en `NOTICE` y se debe citar el modelo base zai-org/GLM-4.6V-Flash.
- Proyecto comunitario independiente: no está afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a esa compañía.
- Solo se incluyen los pesos del decodificador de texto y del LM head en formato empaquetado; la ruta de inferencia completa con entrada de imagen en Tenstorrent no está especificada en la model card.
- El benchmark de rendimiento se ha medido con batch 1 y decodificación eager; el throughput en producción con mayor batch o técnicas de decodificación optimizadas no está documentado.
- El modelo tiene solo 28 descargas y 0 likes en el momento de la consulta, por lo que el soporte de la comunidad es escaso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.6v-flash-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
