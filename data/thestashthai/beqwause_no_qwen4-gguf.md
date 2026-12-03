# thestashthai/BeQwause_no_qwen4-GGUF

## Resumen

BeQwause_no_qwen4 es una cuantizacion GGUF del modelo Qwen3.8-Flash-Next (125B-A6B, arquitectura MoE con 512 expertos y 48 capas), publicada por el usuario thestashthai bajo licencia Apache 2.0. El autor la ha disenado especificamente para inferencia con bucle de profundidad recurrente T=2 en el runtime Adamant/Basalt, sobre hardware de consumo: una unica RTX 4070 Ti SUPER de 16 GB de VRAM junto con 64 GB de DDR5. El nombre es un guino humoristico a la espera de Qwen 4.

La aportacion principal no es el modelo base, sino la receta de cuantizacion LoopUD-IQ2_XL (70,71 GiB, 3,43 bits por peso), que trata de forma asimetrica las distintas capas: protege el nucleo recurrente (capas L16-L31 mas la capa final L47) con IQ3_XXS e IQ4_NL, mantiene el backbone denso, la atencion, los expertos compartidos y la salida en Q8_0/BF16/F32, y comprime el resto de capas MoE con IQ2_S y Q2_0. El resultado es un archivo que cabe en 64 GB de RAM y que, segun el autor, alcanza 70,9 tok/s de decodificacion con una tasa de aceptacion MTP del 74,8%.

Es relevante para desarrolladores que quieran ejecutar un modelo de 176.943.899.520 parametros totales en una sola GPU de consumo, aceptando un compromiso medible en perplejidad (3,907 en WikiText-2 con T=2, frente a 2,530 del UD-IQ2_XS de referencia de Unsloth). El autor documenta abiertamente ese coste, lo que facilita la decision de adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de profundidad recurrente (looped-LM), 48 capas, 512 expertos; modelo base Qwen3.8-Flash-Next |
| Parametros totales | 176.943.899.520 (aproximadamente 177B, etiquetado como 125B-A6B) |
| Parametros activos | A6B segun la nomenclatura del modelo base (no se detalla el desglose exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LoopUD-IQ2_XL (mezcla de IQ2_S, Q2_0, IQ3_XXS, IQ4_NL, Q8_0, BF16 y F32); 3,43 BPW; 70,71 GiB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 70,71 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 48 capas y 512 expertos, disenado para ejecutarse con bucle de profundidad recurrente: el nucleo de 16 capas (L16-L31) se recorre dos veces cuando se opera con T=2. Esta repeticion implica que cualquier error de cuantizacion en ese tramo se amplifica, de ahi que la receta LoopUD asigne mayor precision (IQ3_XXS en gate/up e IQ4_NL en down) precisamente a esas capas y a la capa final L47. Los expertos compartidos, la atencion y las hyper-connections se mantienen en Q8_0, BF16 o F32 para preservar el enrutamiento.

La cuantizacion se calibro a partir de la version Q8_0 de unsloth/Qwen3.8-Flash-Next (175,3 GiB) usando una imatrix con 926 de 926 entradas. La tabla de tokens de entrenamiento, la composicion del dataset y las fases de RLHF o DPO del modelo base no se detallan en la informacion disponible. La innovacion tecnica destacable es la propia receta de cuantizacion dinamica consciente del bucle y el uso de decodificacion especulativa MTP (multi-token prediction), con una tasa de aceptacion del 74,8% medida en el hardware de referencia.

## Capacidades

- Generacion de texto conversacional en formato GGUF compatible con endpoints.
- Razonamiento matematico de nivel olimpiada: 9 de 10 tareas resueltas en la suite del autor con T=2.
- Generacion de codigo Python algoritmico con pruebas unitarias: 8 de 8 (100%).
- Tool calling y function calling: 7 de 8 en el harness BoB/Hermes.
- Soporte de bucle de profundidad recurrente T=2, que incrementa el computo efectivo sin aumentar el numero de parametros.
- Decodificacion especulativa MTP integrada en el runtime Adamant/Basalt.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de codigo en local: el modelo resuelve 8 de 8 tareas de codigo Python con pruebas unitarias, por lo que puede integrarse en un flujo de generacion y validacion automatica de funciones sobre una sola GPU de 16 GB.
- Razonamiento matematico asistido: con 9 de 10 en tareas de olimpiada, es adecuado para tutoria o verificacion de problemas paso a paso en entornos sin conexion.
- Agentes con tool calling: el harness BoB/Hermes obtiene 7 de 8, suficiente para prototipar agentes multi-paso que invocan APIs locales.
- Despliegue en estaciones de trabajo modestas: al caber en 64 GB de RAM con 16 GB de VRAM, permite servir un modelo de 177B de parametros totales en equipos de desarrollo sin GPU de datacenter.
- Experimentacion con bucles de profundidad: sirve como banco de pruebas para investigar el efecto de T=2 en calidad y latencia sobre pesos cuantizados.
- Generacion de texto conversacional de larga duracion: la tasa MTP del 74,8% y los 70,9 tok/s permiten sesiones interactivas fluidas en local.
- Evaluacion comparativa de recetas de cuantizacion: el repositorio incluye la receta exacta de tipos de tensor, lo que facilita reproducir o modificar el esquema.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluados con T=2 en una RTX 4070 Ti SUPER de 16 GB y 64 GB de RAM, sobre una suite de 26 tareas y perplejidad WikiText-2 de 5.100 tokens:

| Modelo (T=2) | Tamano expertos | Puntuacion total | Matematicas | Codigo | Harness | tok/s decodificacion | Aceptacion MTP | PPL WikiText-2 (T=1 / T=2) |
|---|---|---|---|---|---|---|---|---|
| BeQwause_no_qwen4 (LoopUD-IQ2_XL) | 38,79 GiB | 24/26 | 9/10 | 8/8 | 7/8 | 70,9 | 74,8% | 3,907 / 4,242 |
| Broot-65B LoopUD-IQ4_XS (256 expertos) | 29,00 GiB | 25/26 | 10/10 | 8/8 | 7/8 | 58,4 | 71,3% | 7,226 / 7,637 |
| Qwen3.8-FN UD-IQ2_XS (referencia Unsloth) | 38,79 GiB | 26/26 | 10/10 | 8/8 | 8/8 | 74,3 | no disponible | 2,530 / 2,742 |

## Requisitos de hardware

- VRAM: el autor prueba con 16 GB (RTX 4070 Ti SUPER); el PLE se transmite desde RAM o disco, con coste cero de VRAM.
- RAM: 64 GB de DDR5 recomendados; el autor describe la receta como segura para 64 GB.
- Almacenamiento: 70,71 GiB para el GGUF, mas el espacio de la receta.
- GPU recomendadas: RTX 4070 Ti SUPER 16 GB verificada; modelos con 16 GB o mas de VRAM y 64 GB de RAM del sistema como minimo.
- Despliegue: runtime Adamant/Basalt (libreria basalt); compatibilidad con otros motores GGUF no confirmada.
- Rendimiento medido: 70,9 tok/s de decodificacion con 74,8% de aceptacion MTP en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion suite | PPL WikiText-2 (T=2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BeQwause_no_qwen4 LoopUD-IQ2_XL | 177B totales (A6B) | no disponible | 24/26 | 4,242 | Apache 2.0 | GGUF en Hugging Face |
| Broot-65B LoopUD-IQ4_XS | 65B (A6B), 256 expertos | no disponible | 25/26 | 7,637 | no disponible | GGUF en Hugging Face |
| Qwen3.8-FN UD-IQ2_XS (Unsloth) | 177B totales (A6B) | no disponible | 26/26 | 2,742 | Apache 2.0 | GGUF en Hugging Face |

## Limitaciones y advertencias

- La perplejidad empeora respecto a la referencia UD-IQ2_XS de Unsloth (3,907 frente a 2,530 en T=1; 4,242 frente a 2,742 en T=2), por la asignacion de Q2_0 sin imatrix a las capas L00-L04 y L32-L46.
- El bucle T=2 degrada la perplejidad incluso en el propio modelo (3,907 en T=1 frente a 4,242 en T=2), por lo que conviene validar la calidad en el dominio concreto antes de produccion.
- La puntuacion de la suite es inferior a la referencia (24/26 frente a 26/26); falla una tarea de matematicas y una de tool calling.
- Solo se ha verificado en el runtime Adamant/Basalt; el soporte en llama.cpp, Ollama, vLLM u otros motores no esta documentado.
- El autor reconoce que la receta v2 deberia mantener IQ3/IQ4 en las capas tempranas y tardias; esta version es un primer intento.
- No se detallan sesgos, composicion del dataset, idiomas ni longitud de contexto del modelo base, lo que limita la evaluacion de riesgos de alucinacion y sesgo.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.8-Flash-Next deben verificarse de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thestashthai/BeQwause_no_qwen4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de referencia para calibracion: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Linea complementaria de 65B: https://huggingface.co/thestashthai/Broot-65B-A6B-GGUF
- Documentacion tecnica del autor: https://canopyseeds.com/knowledge/broot-65b-looped-quant/
- Runtime Adamant: https://github.com/tyoung515-svg
