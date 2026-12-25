# Zubr-AI/Veda-Coder

## Resumen

Veda-Coder es un modelo de autocompletado de codigo de 11 millones de parametros desarrollado por Zubr-AI, entrenado desde cero sobre una arquitectura GPT-2 con tokenizacion a nivel de byte UTF-8 (`vocab_size = 256`). Su proposito es la finalizacion rapida de codigo en local para HTML, CSS, JavaScript, TypeScript y comandos de shell de macOS (zsh/bash), con un enfoque en inferencia ligera sobre CPU y dispositivos moviles.

La particularidad tecnica del modelo es la integracion de Vocabulary-Constrained Token Generation (VCTG), un mecanismo que restringe el espacio de busqueda durante la decodificacion para imponer fronteras sintacticas y evitar derivas de lenguaje, junto con VCTG Tree, una jerarquia semantica de tres niveles (grupo general, subgrupos y minigrupos) disenada para mantener el contexto local y el seguimiento de bloques estructurales en completados extensos.

Es relevante como ejemplo de modelo compacto experimental y educativo que combina un transformer minimo con restricciones de decodificacion en lugar de escalar parametros. La licencia Apache-2.0 permite uso personal, educativo y comercial, si bien el propio autor advierte de que las completaciones de logica compleja pueden ser imperfectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only), ~11M parametros, entrenado desde cero |
| Parametros totales | 10.991.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el README solo documenta ejecucion en float32) |
| Idiomas soportados | no disponible (los tags del Hub no listan idiomas; el modelo opera sobre bytes UTF-8) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Veda-Coder emplea un transformer GPT-2 decoder-only de aproximadamente 11M de parametros, entrenado desde cero con tokenizacion byte-level UTF-8: cada token corresponde directamente a un byte crudo y el vocabulario tiene 256 entradas. Los prompts deben comenzar con un byte nulo (`\x00`), seguido de una etiqueta de lenguaje (`<js>`, `<html>`, `<css>`, `<ts>`, `<sh>`) y el prefijo de codigo. La decodificacion combina el transformer con VCTG en modo hibrido: filtrado estricto o sesgo suave sobre logits (`vctg_boost`), mas el arbol jerarquico VCTG Tree de tres niveles para gestionar contexto local, bloques estructurales (etiquetas, funciones, flags de CLI) y memoria rodante en completados largos.

El entrenamiento se realizo sobre una mezcla curada de plantillas propietarias de autocompletado HTML/CSS/JS/TS y shell de macOS, documentacion de CLI procedente de `tldr-pages/tldr` (CC BY 4.0) y repositorios open source de frontend y backend: `mdn/learning-area`, `twbs/bootstrap`, `h5bp/html5-boilerplate`, `necolas/normalize.css`, `tastejs/todomvc`, `lodash/lodash`, `expressjs/express`, `axios/axios`, `sindresorhus/ky`, `colinhacks/zod`, `pmndrs/zustand` y `vuejs/core`. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Autocompletado de codigo en HTML, CSS, JavaScript y TypeScript.
- Generacion de comandos de shell de macOS (zsh y bash).
- Decodificacion restringida por vocabulario (VCTG) que bloquea caracteres fuera del dominio y fuerza salida UTF-8 valida.
- Modo hibrido de decodificacion: filtrado VCTG estricto o sesgo de logits (`vctg_boost`).
- Gestion de contexto mediante VCTG Tree (grupos, subgrupos y minigrupos) para mantener alcance local y bloques estructurales.
- Inferencia rapida orientada a CPU y hardware movil gracias al espacio de busqueda restringido.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Editor de codigo con autocompletado local: el modelo completa prefijos de JS/TS a partir de la etiqueta de lenguaje y el byte nulo inicial, sin necesidad de GPU, adecuado para IDEs ligeros y entornos con recursos limitados.
- Asistencia en plantillas HTML/CSS: genera cierres de etiquetas, estructura de documentos y reglas de estilo consistentes gracias al filtrado sintactico de VCTG.
- Autocompletado de comandos de terminal en macOS: sugiere flags y subcomandos de zsh/bash entrenados con tldr-pages, util en herramientas de consola tipo asistente.
- Prototipado de interfaces con frameworks frontend: completa fragmentos de codigo de lodash, zustand, zod, express o axios presentes en el corpus de entrenamiento.
- Educacion y demostracion de decodificacion restringida: Veda-Coder sirve como caso practico para explicar VCTG, el sesgo de logits y la jerarquia semantica en un modelo de bajo coste.
- Extension de telemetria o autocompletado en movil: al ejecutarse en CPU y con ~11M de parametros, puede embeberse en aplicaciones que requieran generacion rapida en el dispositivo.
- Evaluacion de tecnicas de tokenizacion byte-level: el modelo es un banco de pruebas para comparar vocabularios byte-level frente a BPE en tareas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- En float32, los 10.991.616 parametros ocupan aproximadamente 44 MB de pesos, por lo que cabe practicamente en cualquier GPU consumer, CPU moderna o dispositivo movil.
- No se documentan cuantizaciones oficiales (GGUF, int8, int4); el README muestra exclusivamente ejecucion en `torch.float32`.
- El README indica que esta disenado para inferencia rapida en CPU y movil mediante VCTG, pero no ofrece cifras de latencia ni throughput.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` es la ruta documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la libreria VCTG figura como dependencia de decodificacion.
- Una GPU A100, H100 o RTX 4090 esta sobredimensionada para este modelo; una RTX 3060 o inferior, una CPU multicore o un Apple Silicon serian suficientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Veda-Coder | 10.991.616 | no disponible | Autocompletado byte-level con VCTG | Apache-2.0 |
| CodeGen-350M-Mono | 350M | 2048 | Generacion de codigo general | Apache-2.0 |
| StarCoder2-3B | 3B | 16.384 | Generacion de codigo multi-lenguaje | BigCode con condiciones |
| SantaCoder | 1.1B | 2048 | Generacion de codigo | BigCode con condiciones |

No hay datos de benchmarks comparativos publicados para Veda-Coder, por lo que la comparacion de rendimiento con estos modelos no esta disponible.

## Limitaciones y advertencias

- Es un modelo experimental y educativo: el propio autor advierte de completaciones imperfectas en logica compleja.
- Riesgo de alucinacion sobre APIs, librerias o comandos no presentes en el corpus, especialmente en proyectos que dependan de versiones recientes de frameworks.
- No se especifican sesgos conocidos, pero el corpus esta dominado por JavaScript/TypeScript, HTML, CSS y shell de macOS, lo que deja fuera otros lenguajes y sistemas operativos.
- El idioma de los comentarios o documentacion generados no esta documentado; el Hub no lista idiomas.
- La longitud de contexto no esta disponible, por lo que no se puede garantizar comportamiento en prompts extensos.
- La tokenizacion byte-level implica secuencias mas largas y flujos de salida mas lentos por byte frente a BPE en textos largos, aun con el filtrado de VCTG.
- La dependencia de una libreria especifica (VCTG) limita la portabilidad a herramientas que solo admitan transformers estandar.
- La licencia Apache-2.0 permite uso comercial, aunque las atribuciones del corpus (tldr-pages CC BY 4.0 y licencias de los repositorios open source) deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/Zubr-AI/Veda-Coder
- tldr-pages (cita de licencia en la model card): https://github.com
- Repositorios de corpora citados en la model card: `mdn/learning-area`, `twbs/bootstrap`, `h5bp/html5-boilerplate`, `necolas/normalize.css`, `tastejs/todomvc`, `lodash/lodash`, `expressjs/express`, `axios/axios`, `sindresorhus/ky`, `colinhacks/zod`, `pmndrs/zustand`, `vuejs/core`
- No se han encontrado otros enlaces a papers, blogs, repositorios ni demos en la informacion disponible.
