# werr-lab/fns-core-24b

## Resumen

FNS Core 24B es un modelo de werr-lab etiquetado como "fractal-neural-synthesis" (FNS), una propuesta que sustituye las matrices de pesos estaticas de tamano O(N) por una sintesis determinista de pesos en tiempo de ejecucion a partir de una semilla de coordenadas cuadraticas complejas de 24 bytes, `Θ = (cₓ, cᵧ, zoom)`, bajo la iteracion `f_c(z) = z² + c`. El nombre "24B" no debe interpretarse como 24.000 millones de parametros: la model card asocia el "24" al almacenamiento persistente de 24 bytes (3 × float64) y no publica ningun recuento de parametros.

El proyecto se presenta como un mecanismo de "System-1" para controladores embebidos y fronteras de reflejo deterministas, explicitamente acotado por capacidad de Shannon/Kolmogorov y descrito como complementario, no sustituto, de los LLM de tipo "System-2". La implementacion de referencia reportada ocupa 1.326 bytes de Flash en un ARM Cortex-M4 en punto fijo Q16.16 (`.text = 1.302 B`, `.rodata = 24 B`, `.bss = 0 B`), con verificacion formal en Lean 4.

Es relevante ahora por su propuesta radical de "zero-vram" y despliegue en microcontroladores, aunque la ausencia de benchmarks de tareas, de datos de entrenamiento y de recuento de parametros limita seriamente su evaluabilidad como modelo de lenguaje en el sentido convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fractal Neural Synthesis (sintesis procedural de pesos desde semilla cuadratica compleja); no se especifica si es transformer, MoE, SSM o hibrida |
| Parametros totales | no disponible (el "24B" del nombre corresponde a 24 bytes de almacenamiento persistente, no a miles de millones de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la implementacion embebida usa punto fijo Q16.16) |
| Idiomas soportados | no disponible |
| Licencia | bsl-1.1 (Business Source License 1.1), etiquetada como "other" en Hugging Face |
| Formato de pesos | no disponible (almacenamiento persistente de 24 bytes: 3 × float64) |

## Arquitectura y entrenamiento

La arquitectura se describe como Fractal Neural Synthesis: en lugar de tensores de pesos estaticos de coste O(N), los pesos se derivan de forma determinista en tiempo de ejecucion a partir de una semilla `Θ = (cₓ, cᵧ, zoom)` mediante la iteracion del conjunto de Mandelbrot `f_c(z) = z² + c`. El almacenamiento persistente es constante, O(1), de 24 bytes. La model card reporta una implementacion en ARM Cortex-M4 con aritmetica de punto fijo Q16.16 que ocupa 1.326 bytes de Flash en total, sin seccion `.bss`.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre si existe un proceso de entrenamiento convencional (preentrenamiento, RLHF o DPO). La unica garantia formal reportada es una verificacion en Lean 4 de la clausura de sub-ideal principal en `ZMod 9` (`I₃ = {0, 3, 6}`) y de la seguridad frente a desbordamiento en Q16.16, con cero `sorry`. El autor acota explicitamente el alcance a fronteras de reflejo deterministas ("System-1") y lo describe como complementario a los LLM "System-2".

## Capacidades

- Generacion de texto: no disponible; la model card no documenta ninguna capacidad de generacion de lenguaje natural.
- Razonamiento, codigo, matematicas: no disponible.
- Vision y audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor lo situa explicitamente en el ambito "System-1", no en razonamiento deliberativo.
- Capacidades multilingues: no disponible.
- Capacidad especial documentada: derivacion procedural de pesos con almacenamiento constante (24 bytes) y ejecucion en microcontroladores ARM Cortex-M4 con 1.326 bytes de Flash.
- Verificacion formal: propiedades de clausura en `ZMod 9` y seguridad de desbordamiento Q16.16 comprobadas en Lean 4.

## Casos de uso

- Controladores embebidos deterministas: el modelo esta disenado para fronteras de reflejo "System-1" en microcontroladores con restricciones severas de memoria; con 1.326 bytes de Flash en Cortex-M4 encaja en MCU de gama baja donde un LLM es inviable.
- Firmware de bajo consumo en ARM Cortex-M4: la aritmetica Q16.16 y la ausencia de `.bss` permiten integrar la logica en dispositivos con decenas de kilobytes de RAM, sin cargar matrices de pesos.
- Verificacion formal de componentes criticos: las pruebas en Lean 4 sobre `ZMod 9` y la seguridad de desbordamiento Q16.16 permiten usar el componente en sistemas donde se exige evidencia mecanizada de propiedades.
- Prototipado de "zero-vram": util para experimentar con sintesis procedural de pesos en entornos sin GPU y comparar el enfoque frente a redes convencionales.
- Investigacion reproducibilidad: la semilla de 24 bytes permite distribuir el "modelo" como un unico valor constante, lo que simplifica la replicacion exacta en laboratorio.
- Educacion y demostraciones: el playground en navegador permite inspeccionar la sintesis de pesos sin infraestructura de inferencia.
- Nota: no se documentan casos de uso de procesamiento de lenguaje natural, atencion al cliente, generacion de codigo ni agentes; no deben asumirse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de ingenieria: 24 bytes de almacenamiento persistente, 1.326 bytes de Flash en ARM Cortex-M4 (`.text = 1.302 B`, `.rodata = 24 B`, `.bss = 0 B`) y verificacion formal en Lean 4 con cero `sorry`. No hay MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 bytes segun el autor ("zero-vram"); el almacenamiento persistente es de 24 bytes.
- GPU recomendadas: no aplica; el objetivo declarado son microcontroladores ARM Cortex-M4 en punto fijo Q16.16.
- Cabe en consumer GPU: si, en el sentido de que no requiere GPU; la ejecucion de referencia es bare-metal en MCU.
- Opciones de despliegue: paquete `werrio` (`pip install werrio`) y compilacion bare-metal para ARM Cortex-M4; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (sintesis procedural de pesos o despliegue en microcontroladores), ni datos de rendimiento que permitan una comparacion cuantitativa con LLM de tamano similar.

## Limitaciones y advertencias

- Ausencia total de benchmarks de tareas: no hay evidencia publicada de capacidades de lenguaje, razonamiento o codigo.
- Recuento de parametros no disponible: el "24B" del nombre alude a 24 bytes de almacenamiento, no a 24.000 millones de parametros; no debe citarse como modelo de 24B en el sentido habitual.
- Alcance acotado por el propio autor: disenado para "System-1" y controladores embebidos, explicitamente limitado por capacidad de Shannon/Kolmogorov y descrito como complementario a los LLM "System-2".
- Idiomas y contexto no disponibles: no se documenta soporte multilingue ni ventana de contexto.
- Licencia BSL 1.1: es una licencia source-available con restricciones de uso comercial (habitualmente con periodo de conversion a licencia abierta); revisar los terminos en el enlace de licencia antes de uso en produccion.
- Riesgo de alucinacion: no evaluado; sin benchmarks ni documentacion de comportamiento en lenguaje natural, no es posible estimarlo.
- Sesgos conocidos: no disponibles.
- Madurez: 0 descargas y 0 likes en Hugging Face en el momento de la consulta; proyecto de investigacion con cuatro preprints asociados, sin adopcion documentada.
- Dependencia de un runtime propio (`werrio`): no hay soporte documentado en ecosistemas estandar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/werr-lab/fns-core-24b
- arXiv 2611.32393 (monografia fundacional v4.0): https://arxiv.org/abs/2611.32393
- alphaXiv 2611.32393 (poster v2): https://www.alphaxiv.org/abs/2611.32393
- SSRN 7659198 (v4.0): https://papers.ssrn.com/abstract=7659198
- Zenodo DOI 10.5281/zenodo.22774934 (v4.0): https://doi.org/10.5281/zenodo.22774934
- arXiv 2609.30115 (Orbital Error Dynamics v4.0): https://arxiv.org/abs/2609.30115
- HF Paper 2609.30115: https://huggingface.co/papers/2609.30115
- arXiv 2609.25498 (WERR Map v3.0): https://arxiv.org/abs/2609.25498
- HF Paper 2609.25498: https://huggingface.co/papers/2609.25498
- arXiv 2609.33066 (verificacion formal): https://arxiv.org/abs/2609.33066
- Playground en navegador: https://huggingface.co/spaces/werr-lab/fractal-neural-synthesis-playground
- Pagina del proyecto: https://werr.io
- Repositorio de codigo: https://github.com/pCwOrM/fractal-neural-synthesis
- Licencia: https://github.com/pCwOrM/werr/blob/main/LICENSE
