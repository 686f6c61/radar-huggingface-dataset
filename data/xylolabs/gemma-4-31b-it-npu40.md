# Xylolabs/gemma-4-31B-it-NPU40

## Resumen

Xylolabs/gemma-4-31B-it-NPU40 es una compilacion cuantizada del decodificador de texto de google/gemma-4-31B-it (revision 842da379) orientada a una tarjeta NPU PCIe. No es un modelo nuevo: es un artefacto derivado cuyo proposito es ejecutar el modelo base sobre aceleradores NPU mediante el compilador npu40-open-compiler de Xylolabs.

El paquete contiene un unico fichero `gemma4_31b_it_w4w6a16o16_global8.n40pack` de 18,28 GB, con pesos cuantizados a 4 y 6 bits y activaciones en 16 bits. El repositorio completo ocupa 18,3 GB. La cuantizacion reduce el peso respecto al modelo original en precision nativa y permite encajar un modelo de 31B de parametros en el subsistema de memoria de una NPU PCIe.

Es relevante ahora por dos motivos: la aparicion de una via de despliegue en NPU alternativa a GPU para modelos de la familia Gemma 4, y la advertencia explicita del autor de que el formato de contenedor es el anterior, por lo que `npu40-rt` solo podra cargarlo tras sustituirlo por copias convertidas en este mismo repositorio. La licencia propia del paquete (Xylolabs Proprietary License 1.0) es distinta de la del modelo base, que sigue bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (decodificador de texto del modelo base google/gemma-4-31B-it) |
| Parametros totales | no disponible; el identificador indica 31B en el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos de 4 y 6 bits, activaciones de 16 bits (esquema w4w6a16o16, grupo global 8) |
| Idiomas soportados | no disponible |
| Licencia | Xylolabs Proprietary License 1.0 (artefactos compilados); modelo base bajo Apache 2.0 |
| Formato de pesos | n40pack (contenedor propietario para npu40) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada: la model card solo indica que estos ficheros contienen el decodificador de texto de google/gemma-4-31B-it en la revision `842da3794eaa0b77d5f08bae87a17459d91ff475`, compilado para una tarjeta NPU PCIe con npu40-open-compiler. Tampoco hay datos sobre volumen de tokens, composicion del dataset, ni fases de RLHF, DPO o posterior.

La innovacion tecnica del paquete es de despliegue, no de modelado: la conversion a un formato `n40pack` con cuantizacion mixta 4/6 bits en pesos y activaciones a 16 bits, que reduce el artefacto a 18,28 GB. La model card advierte de que los ficheros usan el layout de contenedor anterior, de modo que `npu40-rt` solo podra cargarlos despues de que copias convertidas reemplacen a estos en el repositorio.

## Capacidades

- Generacion de texto en el pipeline `text-generation`, heredada del modelo base.
- Capacidades concretas de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada (si el modelo base incluye vision, esta compilacion cubre solo el decodificador de texto).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial destacada: ejecucion en NPU PCIe mediante el runtime n40 de Xylolabs, no en GPU convencional.

## Casos de uso

- Despliegue en tarjetas NPU PCIe: el paquete esta compilado especificamente para hardware NPU y se cargaria con `npu40-rt` (previo conversion al layout nuevo del contenedor), cubriendo escenarios donde no hay GPU disponible o donde se busca descargar el computo de GPU.
- Servidores de inferencia con acelerador dedicado: un modelo de 31B cuantizado a 4/6 bits en un artefacto de 18,28 GB permite alojar el decodificador en una NPU PCIe sin depender de VRAM de NVIDIA o AMD.
- Generacion de texto en backend propio: al conservar el pipeline `text-generation` del modelo base, sirve como motor de texto para aplicaciones internas que ya han estandarizado el runtime n40.
- Evaluacion de cuantizacion en NPU: util como referencia para comparar la calidad del esquema w4w6a16o16 frente al modelo original Apache 2.0 en cargas de texto.
- Integracion en pipelines corporativos con requisitos de trazabilidad: el repositorio incluye LICENSE y NOTICE con el empaquetado atribuido a Jiyong Youn (hletrd), Xylolabs Inc., lo que facilita la auditoria de procedencia del artefacto.
- Prototipado de arquitecturas heterogeneas: permite montar entornos donde la NPU ejecuta el decodificador de texto y otras piezas del sistema (orquestacion, RAG, postprocesado) corren en CPU o GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: tarjeta NPU PCIe compatible con el compilador npu40-open-compiler y el runtime `npu40-rt`.
- Tamano del artefacto: 18,28 GB el fichero `.n40pack`; 18,3 GB el repositorio completo. Es el dato de partida para dimensionar la memoria del acelerador.
- VRAM en GPU: no aplica; el paquete esta compilado para NPU y no se distribuye en safetensors ni GGUF.
- GPU recomendadas: no disponibles para este artefacto.
- Opciones de despliegue: `npu40-rt` sobre NPU PCIe. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Estado de carga: la model card advierte de que el layout de contenedor es el anterior y que `npu40-rt` solo lo cargara cuando copias convertidas reemplacen a los ficheros actuales en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-NPU40 | 31B (segun identificador del base) | no disponible | n40pack, 18,28 GB, w4w6a16o16 | Xylolabs Proprietary 1.0 (artefactos) | NPU PCIe |
| google/gemma-4-31B-it | 31B (segun identificador) | no disponible | no disponible | Apache 2.0 | GPU/CPU segun formato distribuido |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de carga: los ficheros usan el layout de contenedor anterior; `npu40-rt` no puede cargarlos hasta que se sustituyan por copias convertidas en este repositorio.
- Licencia restrictiva: los artefactos compilados y los textos estan bajo Xylolabs Proprietary License 1.0, no bajo Apache 2.0. El uso comercial de este paquete concreto requiere revisar los terminos de esa licencia, aunque el modelo base sea Apache 2.0.
- Dependencia de hardware propietario: el artefacto solo es utilizable en NPU PCIe con el stack de Xylolabs; no es portable a GPU ni a CPU.
- Alcance parcial del modelo: el paquete contiene unicamente el decodificador de texto del modelo base; cualquier otra modalidad del base (vision u otras) queda fuera.
- Idiomas y contexto: sin datos declarados, por lo que no se puede garantizar cobertura multilingue ni una ventana de contexto concreta.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la degradacion introducida por la cuantizacion 4/6 bits frente al modelo original.
- Sin traccion en la comunidad: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de encontrar soporte o pruebas de terceros.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-NPU40
- Modelo base: https://huggingface.co/google/gemma-4-31B-it (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`)
- Repositorio del compilador: https://github.com/XylolabsInc/npu40-open-compiler
- Repositorio de referencia del empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: archivo LICENSE del repositorio
- Licencia del modelo original: archivo LICENSE-ORIGINAL del repositorio
- Atribucion: archivo NOTICE del repositorio
