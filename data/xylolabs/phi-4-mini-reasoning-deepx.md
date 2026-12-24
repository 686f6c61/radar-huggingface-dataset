# Xylolabs/Phi-4-mini-reasoning-DEEPX

## Resumen

Phi-4-mini-reasoning-DEEPX es un empaquetado cuantizado a 8 bits del modelo microsoft/Phi-4-mini-reasoning, publicado por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo: reproduce los pesos del modelo base de Microsoft (revision 0e3b1e2d02ee) en 115 grafos DXNN de 8 bits que permanecen residentes en 3,60 GiB de DRAM de la NPU, destinados a entornos de borde (edge) con restricciones de memoria y latencia.

El modelo base es un transformer ligero de la familia Phi-4, ajustado con datos sinteticos densos en razonamiento y especializado en matematicas de varios pasos. Su relevancia para desarrolladores radica en que demuestra un despliegue real de un modelo de razonamiento sobre accelerador dedicado en formato M.2, con metricas de fidelidad frente a FP32 (KL de 0,0513 en WikiText-2 y top-1 del 90,1 %), a cambio de limitar la ventana efectiva a 4.096 tokens, muy por debajo de los 128K del modelo original.

El packing es altamente especifico: el host (CPU) calcula embeddings, normalizaciones, atencion, muestreo y, en las capas 1 y 3, las 8 entradas mas grandes de `down` por token; la NPU ejecuta el resto de las operaciones. El proyecto es comunitario e independiente, no afiliado a DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Phi-4-mini-reasoning, empaquetado como 115 grafos DXNN de 8 bits para NPU DX-M1 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en este empaquetado (el modelo base soporta 128K) |
| Tipos de cuantizacion | 8 bits (DXNN graphs); el repo declara relacion base_model_relation: quantized |
| Idiomas soportados | no disponibles (la model card indica problemas en coreano, que a menudo produce respuestas en chino o mixtas incluso en FP32) |
| Licencia | MIT (heredada de microsoft/Phi-4-mini-reasoning) |
| Formato de pesos | Grafos DXNN y carpeta `pack/` (tokenizer y artefactos de host), libreria dxrt |
| Tamano del repositorio | 11,4 GB en Hugging Face; 6,7 GB de descarga efectiva, de los cuales 2,9 GB son `pack/` |
| Memoria en NPU | 3,60 GiB (115 grafos, carga en 2,3 s) |
| Pipeline | text-generation |
| Libreria | dxrt |

## Arquitectura y entrenamiento

El paquete reproduce el modelo base de Microsoft, que se construye sobre datos sinteticos densos en razonamiento y se ajusta para tareas de razonamiento matematico avanzado. Xylolabs lo cuantiza a 8 bits y lo descompone en 115 grafos DXNN que se ejecutan en la NPU DX-M1 con el runtime dx-open-runtime (version 0.5.0 de `dx_open_llm`, driver dxm1-open 3.2.3). La particion es hibrida: el host ejecuta embeddings, normalizaciones, atencion, muestreo y, en las capas 1 y 3, las 8 entradas mas grandes de cada proyeccion `down` por token; la NPU ejecuta el resto. Los pesos y el tokenizer se distribuyen en una carpeta `pack/` que debe descargarse junto a `graphs/`, ya que ambas partes solo funcionan conjuntamente y el modelo debe descargarse en una carpeta vacia.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. El ajuste de cuantizacion de Xylolabs mantiene la fidelidad frente a PyTorch FP32 con una KL de 0,0513 y un top-1 del 90,1 % en 4.088 filas de WikiText-2, y KL de 0,1061 y top-1 del 92,8 % en 373 filas de chat; el autor indica que la KL es mayor que en otros packs de 8 bits suyos porque las salidas afiladas de este modelo amplifican el error de cuantizacion.

## Capacidades

- Generacion de texto con enfasis en razonamiento matematico de varios pasos: problemas de palabras avanzados, calculo simbolico y generacion de demostraciones formales.
- Modo de razonamiento con etiquetas think, que se evalua en la model card en el "answer check" (puntuacion 4/7 con el pack, frente a 3/7 en FP32, sin perdidas).
- Razonamiento multi-paso con mantenimiento de contexto entre pasos, limitado a la ventana efectiva de 4.096 tokens de este empaquetado.
- Generacion autoregresiva con decodificacion greedy documentada en los benchmarks y muestreo en el host.
- Capacidad multilingue no evaluada; la model card advierte de respuestas en chino o idioma mixto ante preguntas en coreano, tambien en FP32.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos en dispositivos de borde: el modelo cabe completo en una NPU DX-M1 de 4 GiB y ejecuta a 9,8 tok/s, adecuado para asistentes locales de calculo en equipos sin GPU.
- Tutoria de algebra y calculo en aulas o kioscos: con 4.096 tokens de contexto se cubren enunciados extensos y cadenas de razonamiento moderadas sin depender de la nube.
- Verificacion y generacion de demostraciones formales: el modelo base se diseno para generacion de pruebas formales y calculo simbolico, y el pack mantiene fidelidad frente a FP32 (top-1 del 90,1 % en WikiText-2).
- Prototipado de inferencia en NPU para equipos de ingenieria: el repositorio incluye instrucciones de compilacion (`dx_open_llm` con Rust) y una linea de codigo Python con el tokenizer para construir prompts en IDs, util para validar pipelines edge.
- Evaluacion de cuantizacion y fidelidad de despliegue: el autor publica KL y top-1 frente a FP32, util como referencia para comparar tecnicas de cuantizacion en NPU.
- Despliegue aislado en infraestructura sin GPU: el runtime es Linux con driver dxm1-open y el modelo consume 3,60 GiB de DRAM de la NPU, dejando el escenario de 4 GiB sin espacio para un segundo modelo.

## Benchmarks y rendimiento

Datos publicados por el autor para DX-M1 M.2 (PCIe 3.0 x4, firmware 2.8.1), Ryzen 5 9600X, `dxm1-open 3.2.3`, `dx_open_llm` v0.5.0, prompt de 128 tokens de WikiText-2 y 128 tokens greedy, `--ctx 512`, mediana de 6 ejecuciones iniciadas a 59-60 grados centigrados. KL y top-1 se comparan frente a PyTorch FP32.

| Metrica | Valor |
|---|---:|
| Decodificacion | 9,8 tok/s (102,4 ms/token) |
| Primer token con prompt de 128 tokens | 11,1 s |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0513 / 90,1 % |
| Chat KL / top-1 (373 filas) | 0,1061 / 92,8 % |
| Answer check con razonamiento activo (7 items, EN/KO) | 4/7 (FP32: 3/7, sin perdidas) |
| Memoria de NPU | 3,60 GiB (115 grafos, carga en 2,3 s) |
| Tamano de descarga | 6,7 GB, de los cuales 2,9 GB para el host (`pack/`) |

No se han publicado resultados de benchmarks de referencia (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4), con 3,60 GiB de DRAM de NPU ocupados por los 115 grafos; el autor indica que en una tarjeta de 4 GiB no cabe un segundo modelo al lado.
- Host: se documentan pruebas con Ryzen 5 9600X, 6 hilos (`--threads 6`) y `--spin-us 2000`; el host calcula embeddings, normas, atencion, muestreo y operaciones parciales de las capas 1 y 3.
- Software: Linux con driver dxm1-open (firmware 2.8.1), runtime dx-open-runtime v0.5.0 compilado con Rust, binario `dx_open_llm`, y Python con `tokenizers<1` para el encoder del tokenizer.
- Opciones de despliegue: exclusivamente la ruta DXNN/dx-open-runtime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este empaquetado.
- Latencia y rendimiento: 9,8 tok/s en decodificacion (102,4 ms/token) y 11,1 s hasta el primer token con prompt de 128 tokens; los prompts se leen token a token, por lo que los largos arrancan tarde.
- Almacenamiento: descarga de 6,7 GB; el repositorio ocupa 11,4 GB en Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-DEEPX | no disponible (base Phi-4-mini-reasoning) | 4.096 tokens en este pack | 9,8 tok/s en DX-M1; KL 0,0513 / top-1 90,1 % en WikiText-2 | MIT | Hugging Face + dx-open-runtime |
| microsoft/Phi-4-mini-reasoning | no disponible | 128K tokens | FP32 de referencia en las metricas del pack (answer check 3/7) | MIT | Hugging Face, Azure, ONNX segun enlaces del modelo base |
| microsoft/Phi-4-mini-instruct | no disponible | no disponible en la informacion facilitada | no disponible | MIT | Hugging Face y ONNX segun enlaces del modelo base |
| microsoft/Phi-4-reasoning | no disponible | no disponible en la informacion facilitada | no disponible | MIT | Hugging Face segun enlaces del modelo base |

La comparativa se limita a modelos de la familia Phi-4 referenciados en la model card; no se dispone de datos numericos de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La ventana efectiva es de 4.096 tokens como maximo, aunque el modelo base soporta 128K; cualquier caso que requiera contexto largo queda descartado en este empaquetado.
- La KL es mayor que en otros packs de 8 bits del mismo autor por las salidas afiladas del modelo; el autor lo advierte explicitamente.
- El idioma coreano produce principalmente respuestas en chino o mixtas, incluso en FP32; no hay evaluacion multilingue publicada.
- La model card del modelo base indica que fue disenado y probado solo para razonamiento matematico, no para todos los propositos downstream.
- Prompts largos arrancan tarde porque se leen token a token; el primer token con 128 tokens tarda 11,1 s.
- El pack ocupa 3,60 GiB de DRAM de NPU: en tarjetas DX-M1 de 4 GiB no queda espacio para otro modelo.
- `pack/` y `graphs/` solo funcionan juntos; hay que descargar en una carpeta vacia.
- La linea de Python requiere `pip install 'tokenizers<1'`.
- Proyecto comunitario independiente, no afiliado a DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Riesgo de alucinacion tipico de modelos de lenguaje; no se documenta mitigacion con RLHF observada en la informacion disponible.
- Licencia MIT heredada de microsoft/Phi-4-mini-reasoning; revisar NOTICE y NOTICE.md del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-DEEPX
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning/tree/0e3b1e2d02ee478a3743abe3f629e9c0cb722e0a
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Paper: https://huggingface.co/papers/2504.21233
- Blog del modelo base: https://aka.ms/phi4-mini-reasoning/blog
- Informe tecnico: https://aka.ms/phi4-mini-reasoning/techreport
- Articulo para desarrolladores: https://techcommunity.microsoft.com/blog/azuredevcommunityblog/make-phi-4-mini-reasoning-more-powerful-with-industry-reasoning-on-edge-devices/4409764
- Cookbook: https://github.com/microsoft/PhiCookBook
- Portal Phi: https://azure.microsoft.com/en-us/products/phi
- Demo Azure: https://aka.ms/phi4-mini-reasoning/azure
