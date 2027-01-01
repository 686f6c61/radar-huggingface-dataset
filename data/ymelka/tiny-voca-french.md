# ymelka/tiny-voca-french

## Resumen

tiny-voca-french es un modelo de sintesis de voz (text-to-speech) en frances desarrollado por el usuario ymelka, construido sobre el proyecto tiny-voca. Integra dos componentes: un modelo acustico de 2,53 millones de parametros con cinco voces (tres femeninas y dos masculinas) entrenado desde cero sobre 55,6 horas de audio en frances a 24 kHz, y un modulo neuronal de conversion grafema-fonema (FrenchG2P) de 1,25 millones de parametros que elimina por completo la dependencia de eSpeak NG.

Su relevancia radica en el despliegue: todo el sistema (modelo acustico y G2P) cabe en un unico archivo GGUF de 7,47 MB en cuantizacion Q8_0, con un runtime en JavaScript puro que funciona a 20-24 veces tiempo real y un arranque en frio de 21 ms, sin ONNX Runtime, sin WebAssembly y sin dependencias GPL. El proyecto ha sido continuado por VocaFR (ymelka/vocafr), que amplia a seis voces en un archivo de 4,92 MB y mejora la gramatica de enlace (liaison) del frances; este repositorio permanece publico y sin cambios para integraciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico pulse_vocos (synth_fft=512, synth_hop=128, vocos_band=[8, 42]) + G2P neuronal CTC no autorregresivo (pila ConvNeXt + RoPE, 4 bloques, 125 clases conjuntas de fonema/acento/puntuacion/espacio) |
| Parametros totales | 2.530.726 (acustico) + 1.249.789 (G2P wide) o 903.357 (G2P compact) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; procesa frases completas de forma no autorregresiva en el G2P) |
| Tipos de cuantizacion | GGML Q8_0 (GGUF); ONNX FP32 e INT8 dinamico por canal (solo G2P) |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache-2.0 (modelo acustico, G2P y runtime JS) |
| Formato de pesos | GGUF, ONNX, PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo acustico v2 (pulse_vocos) consta de 2.530.726 parametros y genera cinco voces: F1 (femenina), M1 (masculina), GF2 (femenina), NM (masculina) y SW (femenina). Se entreno desde cero sobre 55,6 horas de habla francesa en mono a 24 kHz. Cuatro de las voces (F1, M1, GF2 y NM) son sinteticas, disenadas a partir de descripciones de texto con Qwen3-TTS y Gemini TTS, y no imitan a ninguna persona real. La voz SW se aprendio de grabaciones de estudio de una hablante real procedentes de la base SIWIS French Speech Synthesis Database, publicada bajo CC BY 4.0.

El modulo FrenchG2P v2 es una pila no autorregresiva de cuatro bloques ConvNeXt con RoPE, entrenada con CTC a nivel de frase sobre 125 clases conjuntas de fonema, acento, puntuacion y espacio, complementada con un Micro-TN v4 determinista para normalizacion de texto. La variante recomendada (g2p_4blk_wide_v2, C=192, FF=512) tiene 1.249.789 parametros y supera a eSpeak NG 1.51 con reglas v4 (267/272) en el benchmark adversarial E01 frances, con 270/272 (99,26%, PER 0,10%). Sobre 4.996 frases naturales francesas no vistas obtiene PER 0,049% (exact_full 98,42%, acento 99,98%, puntuacion 100,0%) y un 98,89% sobre el consenso de 3.868 palabras de Lexique383 (CNRS) y Wiktionary ipa-dict. La variante compacta (g2p_4blk_v2, 903.357 parametros) obtiene 266/272 (97,79%) en E01.

## Capacidades

- Sintesis de voz en frances con cinco voces diferenciadas por genero y origen (tres femeninas, dos masculinas).
- Conversion grafema-fonema neuronal sin espeak-ng, con manejo conjunto de fonemas, acento, puntuacion y limites de frase.
- Normalizacion de texto determinista (Micro-TN v4) previa a la conversion fonetica.
- Ejecucion en navegador con JavaScript puro: el GGUF todo-en-uno de 7,47 MB funciona a ~20-24 veces tiempo real con arranque en frio de 21 ms.
- Salida de audio a 24 kHz mono.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades de LLM: es exclusivamente un modelo TTS.

## Casos de uso

- Lectura en voz alta en el navegador: el GGUF todo-en-uno (7,47 MB) se ejecuta en JavaScript puro a 20-24 veces tiempo real, ideal para aplicaciones web francófonas sin backend ni dependencias WASM.
- Asistentes de voz offline en dispositivos embebidos: el modelo completo ocupa 7,47 MB en Q8_0, cabe en memoria flash minima y elimina la necesidad de eSpeak NG (y su licencia GPL) en el dispositivo.
- Accesibilidad y lectores de pantalla: cinco voces permiten ofrecer opciones de timbre a usuarios con discapacidad visual en aplicaciones francesas, con latencia de arranque de 21 ms.
- Sistemas de anuncios y avisos automatizados: notificaciones de transporte, recordatorios o alertas en frances generadas localmente sin llamadas a API en la nube.
- Prototipado rapido de interfaces conversacionales: el checkpoint PyTorch y los ONNX (FP32 e INT8) permiten integrar el G2P y el acustico en pipelines Python con `--g2p`, sin dependencias externas de fonetizacion.
- Investigacion en TTS de bajo recurso: el modelo sirve como linea base reproducible (codigo abierto, datos y metricas publicados: E01, Lexique383, ipa-dict) para comparar tecnicas de G2P y sintesis compacta.
- Generacion de contenido educativo en frances: locucion de textos con voces sinteticas sin riesgo de suplantacion de personas reales en las voces F1, M1, GF2 y NM.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| E01 frances adversarial (G2P wide v2) | 270/272 (99,26%), PER 0,10%; 9/10 categorias al 100% |
| E01 frances adversarial (G2P compact v2) | 266/272 (97,79%) |
| E01 frances adversarial (eSpeak NG 1.51 + reglas v4) | 267/272 |
| 4.996 frases naturales no vistas | PER 0,049%, exact_full 98,42%, acento 99,98%, puntuacion 100,0% |
| Lexique383 (CNRS) + Wiktionary ipa-dict (3.868 palabras) | 98,89% |
| Consistencia ONNX FP32 vs PyTorch (G2P) | 0/272 diferencias en E01 |
| Rendimiento en navegador (JS puro) | ~20-24x tiempo real; arranque en frio 21 ms |

No se han publicado resultados de benchmarks perceptuales (MOS) ni comparativas acusticas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF todo-en-uno Q8_0 ocupa 7,47 MB; el modelo acustico solo son 2,53M de parametros y el G2P 1,25M, por lo que la inferencia cabe en CPU sin GPU.
- GPU recomendadas: no son necesarias; cualquier CPU funciona, y el checkpoint PyTorch puede ejecutarse en GPU para entrenamiento o evaluacion.
- Cabe en cualquier GPU de consumo (incluso integradas) y en dispositivos embebidos con pocos MB de memoria.
- Opciones de despliegue: runtime JavaScript puro incluido (GGUF de 7,47 MB), ONNX Runtime (FP32/INT8) para el G2P, PyTorch para el checkpoint completo, y ejecucion en Python con `--g2p` sin espeak-ng. No se mencionan vLLM, llama.cpp ni Ollama, ya que no es un LLM.
- Latencia y throughput: ~20-24 veces tiempo real en JavaScript puro en navegador; 21 ms de arranque en frio. No hay datos de latencia en GPU ni en servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Idiomas | Formato | Despliegue |
|---|---|---|---|---|---|
| tiny-voca-french | 2,53M acustico + 1,25M G2P | Apache-2.0 | Frances | GGUF, ONNX, PyTorch | JS puro, ONNX, PyTorch |
| VocaFR (sucesor) | No disponible | Apache-2.0 | Frances | GGUF (4,92 MB, 6 voces) | JS puro, WASM SIMD128 opcional |
| eSpeak NG 1.51 | No aplica (sintesis por reglas) | GPL | Multiples | Nativo | Binario nativo |
| tiny-voca (original) | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion disponible no incluye comparativas con otros modelos neuronales TTS franceses (por ejemplo, modelos de VITS o Piper), por lo que no se pueden aportar cifras de parametros o rendimiento frente a ellos.

## Limitaciones y advertencias

- Cubre unicamente el frances; no admite otros idiomas.
- No es un LLM: no ofrece razonamiento, tool calling ni generacion de texto.
- Las voces F1, M1, GF2 y NM son sinteticas; la voz SW deriva de grabaciones de una persona real bajo CC BY 4.0, con requisitos de atribucion que deben respetarse aunque el modelo se distribuya bajo Apache-2.0.
- El repositorio ha sido superado por VocaFR (ymelka/vocafr); este se mantiene sin cambios, pero no es reemplazo directo de VocaFR (nombres de voz y archivos distintos).
- Las metricas del G2P se centran en el benchmark E01 y en Lexique383/ipa-dict; no se han publicado evaluaciones perceptuales de calidad acustica.
- El alcance del recuento de parametros aparece sin verificar en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el origen de datos de las voces sinteticas (Qwen3-TTS, Gemini TTS) puede implicar condiciones adicionales de los proveedores que conviene revisar antes de producción.

## Enlaces

- [Hugging Face: ymelka/tiny-voca-french](https://huggingface.co/ymelka/tiny-voca-french)
- [Espacio demo en navegador](https://huggingface.co/spaces/ymelka/tiny-voca-french)
- [Code: tiny-voca (rama french)](https://github.com/yoch/tiny-voca)
- [Proyecto base tiny-voca](https://github.com/n4ze3m/tiny-voca)
- [Sucesor del proyecto: VocaFR](https://huggingface.co/ymelka/vocafr)
- [Demo de VocaFR](https://huggingface.co/spaces/ymelka/vocafr)
- [Revision v1 del repositorio](https://huggingface.co/ymelka/tiny-voca-french/tree/v1)
