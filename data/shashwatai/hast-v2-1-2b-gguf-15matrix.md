# shashwatai/Hast-v2.1-2B-GGUF-15Matrix

## Resumen

Hast v2.1-2B-GGUF-15Matrix es la distribucion cuantizada en formato GGUF del modelo shashwatai/Hast-v2.1-2B-SFT-GRPO, un agente de automatizacion de escritorio para Windows 11 basado en Qwen/Qwen3.5-2B, con 1.881.825.088 parametros. Lo desarrolla el usuario shashwatai y su proposito no es la generacion de texto abierta, sino la emision de acciones en un DSL propio que un runtime en Node.js traduce a operaciones sobre el escritorio (clics, teclado, lectura de pantalla). Requiere obligatoriamente el fichero de gramatica GBNF hast_v2.gbnf, el system_prompt.txt y el directorio runtime/; sin ellos la salida es invalida.

El repositorio acompana a los pesos con un estudio controlado de cuantizacion de 5 metodos por 3 niveles (Q2, Q4, Q8), 15 builds en total, ejecutado en llama.cpp b13805 (CUDA 12.8, NVIDIA L4) y verificado en CPU. La receta ganadora, M1_DKL_MEASURED, usa una matriz de importancia calibrada con llama-imatrix --dkl-probe sobre 151 tensores y fija manualmente las capas sensibles (SSM y atencion completa) en Q8_0/F16.

Solo se distribuye como fichero de pesos independiente el backbone Q4 (Hast-v2.1-2B-M1_DKL_MEASURED-Q4.gguf, 1352,43 MB, 5,75 bpw), junto con dos proyectores de vision (mmproj Q8_0 y F16), la matriz de importancia y scripts de arranque. Es relevante porque demuestra que, con cuantizacion medida, un modelo de 2B en Q2 conserva vision util (85,00 % frente al 0,00 % del build vanilla sin imatrix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y bloques SSM (base Qwen/Qwen3.5-2B; bloque MTP blk.24 excluido en la conversion) |
| Parametros totales | 1.881.825.088 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2, Q4 y Q8 en el estudio (Q2_K, Q4_K_M, Q8_0 y mezclas; M1_DKL_MEASURED-Q4 con 284 tensores: F32 151, Q4_K 40, Q5_K 55, Q6_K 2, Q8_0 36); mmproj en Q8_0 y F16 |
| Idiomas soportados | no disponible (la model card declara ingles en los metadatos) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); proyectores mmproj GGUF e imatrix GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-2B, sobre el que se aplico un SFT seguido de GRPO en el checkpoint intermedio shashwatai/Hast-v2.1-2B-SFT-GRPO. La model card describe el resultado como un modelo "action-only" con etiquetas think desactivadas, especializado en mover un escritorio Windows 11 mediante un DSL propio restringido por gramatica GBNF. La conversion a GGUF se hace con convert_hf_to_gguf.py --outtype f16 --no-mtp, lo que preserva los 10 bits de mantisa FP16 y excluye el bloque MTP blk.24 no utilizado. Para la cuantizacion se evitan los I-quants basados en tablas de busqueda y MXFP4, de modo que se mantienen los kernels SIMD enteros en x86 (AVX2 / AVX-VNNI).

La receta M1_DKL_MEASURED usa llama-imatrix --dkl-probe para calibrar y llama-quantize --target-scoring measured --target-size para asignar precision por tensor. Los anclajes de precision son token_embd en Q6_K (Q4) o Q8_0 (Q8), ssm_beta_alpha en F32, ssm_out en Q8_0 (Q4) o F16 (Q8), y k/v/output de atencion completa en Q8_0 (Q4) o F16 (Q8). Las otras cuatro variantes del estudio son M2_UD_STATIC (asignacion estatica por capa), M3_BACKBONE_BOOST (reduce token_embd a Q5_K y sube atencion completa y ffn_down a Q6_K), M4_STANDARD_IMAT (heuristico por defecto de llama.cpp con imatrix) y M5_VANILLA_NO_IMAT (control sin imatrix). No se detalla en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento.

## Capacidades

- Automatizacion de escritorio en Windows 11 mediante un DSL de acciones, no mediante texto libre.
- Emision de salida restringida y validada por gramatica GBNF (hast_v2.gbnf) para llama-server.
- Comprension de imagen (pipeline image-text-to-text) con proyector visual mmproj, evaluada en tareas de vision e iconos de escritorio.
- Soporte de conversacion multi-turno con el prompt de sistema obligatorio (system_prompt.txt).
- Ejecucion via runtime en Node.js sin dependencias (hast-dsl.js, hast-exec.js, hast-shortcuts.js, hast-mcp.js, hast-config.js, hast-client.js, hast-bridge.js, hast_cli.js).
- Compatible con endpoints y con el ecosistema llama.cpp / llama-server.
- No dispone de modo de razonamiento explicito: la model card indica que es zero-think (se omiten las etiquetas think en la generacion).
- Capacidades de codigo general, matematicas o tool calling generico: no disponibles, el modelo esta restringido al DSL.

## Casos de uso

- Automatizacion de tareas repetitivas de escritorio: el runtime traduce la salida del DSL a clics, escritura y lectura de ventanas, lo que permite secuencias de navegacion guiadas por gramatica sin riesgo de texto libre invalido.
- Agentes de escritorio con control visual: al usar el proyector mmproj Q8_0 (364,66 MB) el modelo puede identificar iconos y controles en capturas, evaluado con 71,11 % de acierto en iconos en la media del estudio.
- Despliegue local en maquinas de 8 GB de RAM: el build recomendado Q4 (1352,43 MB) mas el proyector Q8_0 cabe en equipos sin GPU discreta, lo que lo hace apto para portatiles y estaciones modestas.
- Prototipado rapido de agentes RPA: los scripts setup_and_run_hast.py y .bat descargan pesos, DSL, gramatica, verifican SHA-256 y arrancan llama-server en un solo comando, lo que reduce el coste de integracion.
- Investigacion en cuantizacion de modelos pequenos: el repositorio incluye los CSV del estudio de 15 variantes (matrix_15_results.csv, method_overall_ranking_5way.csv, bonus_mmproj_ab.csv) y los registros KLD, utiles para replicar recetas de imatrix medida.
- Pruebas de automatizacion en entornos aislados con requisitos de licencia permisiva: la licencia MIT permite forks, adaptaciones y uso comercial sin restricciones de atribucion no estandar.

## Benchmarks y rendimiento

| Metrica | M1_DKL_MEASURED (media Q2/Q4/Q8) | Otros datos relevantes |
|---|---|---|
| KLD | 0,0207 | M5_VANILLA_NO_IMAT Q2: 11,2x peor KLD |
| Top-1 | 97,88 % | no disponible |
| Token F1 | 39,59 % | M5 Q2: 13,81 %; M1 Q2: 39,18 % |
| Vision | 81,67 % | M5 Q2: 0,00 %; M1 Q2: 85,00 % |
| Icon | 71,11 % | no disponible |
| Parse | no disponible en la media | M5 Q2: 3,3 %; M1 Q2: 100,0 % |
| Composite Score | 75,96 | no disponible |
| Latencia vision en L4 con -fa on y mmproj Q8_0 | 0,336 s (antes 0,464 s, -27,6 %) | precision estable: 80,00 % Hit, 70,00 % Icon |

Los datos provienen de llama.cpp b13805 con CUDA 12.8 sobre NVIDIA L4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El principal foco de error senalado por la model card es el olvido de vision durante el SFT solo-texto (-13,47 pp en SSv2-Desktop completo), superior a la perdida por cuantizacion 4-bit (3,6-4,5 pp).

## Requisitos de hardware

- VRAM/RAM para inferencia: el build recomendado es M1_DKL_MEASURED-Q4 (1352,43 MB) mas mmproj Q8_0 (364,66 MB), disenado para maquinas de 8 GB de RAM. El build Q2 ocupa 901,8 MB de pesos.
- GPU: los benchmarks se ejecutaron en NVIDIA L4; la model card indica que el desarrollo y las pruebas se hicieron en un escritorio con CPU de cuatro nucleos sin GPU discreta, por lo que la inferencia en CPU es viable.
- GPU de consumo: no se dan datos especificos de RTX 4090 u otras; la unica referencia es L4 para los benchmarks.
- Opciones de despliegue: llama.cpp (llama-server con --grammar-file), scripts de arranque para Windows (run_llama_8gb.bat), runtime Node.js; Ollama, vLLM y TGI no aparecen en la informacion disponible.
- Latencia: 0,336 s en vision con -fa on en L4; throughput de texto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Estado |
|---|---|---|---|---|---|
| Hast v2.1-2B GGUF | 1,88 B | no disponible | Si (mmproj) | MIT | Publicado (Q4 y mmproj) |
| Qwen/Qwen3.5-2B (modelo base) | ~2 B | no disponible | no disponible | no disponible en esta ficha | Publicado por el autor original |
| shashwatai/Hast-v2.1-2B-SFT-GRPO | ~2 B (FP16) | no disponible | no disponible | MIT | Publicado como checkpoint base |
| M4_STANDARD_IMAT / M5_VANILLA_NO_IMAT (mismos pesos, otras recetas) | 1,88 B | no disponible | Si | MIT | Solo documentados en CSV y registros KLD |

No hay mas modelos comparables en la informacion proporcionada; los rivales directos son las otras recetas de cuantizacion del propio estudio, donde M1_DKL_MEASURED obtiene la mejor media en KLD, Top-1, Token F1, Vision, Icon y Composite Score.

## Limitaciones y advertencias

- El modelo es action-only: no produce texto libre ni respuestas conversacionales generales utiles; debe usarse con hast_v2.gbnf, system_prompt.txt y runtime/.
- El autor declara pruebas limitadas: hardware de desarrollo escaso (escritorio de cuatro nucleos sin GPU), sin bateria completa de portatiles Windows, por lo que pueden aparecer errores no detectados.
- Sesgos: no se han documentado sesgos especificos en la informacion disponible.
- Riesgo de alucinacion en acciones: aunque la gramatica restringe el formato, la seleccion de acciones puede ser incorrecta; la model card reporta olvido de vision tras el SFT (-13,47 pp en SSv2-Desktop), lo que degrada la fiabilidad visual.
- Idiomas: los metadatos indican ingles; no hay soporte multilingue documentado.
- Longitud de contexto: no documentada, lo que impide planificar conversaciones de larga duracion sin pruebas propias.
- Restricciones legales: licencia MIT, con uso comercial y modificacion permitidos; no se reportan restricciones adicionales.
- En produccion: el build M1_DKL_MEASURED-Q4 depende de la matriz de importancia imatrix_v21_probed.gguf y de los SHA-256 publicados; conviene verificar el checksum al desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashwatai/Hast-v2.1-2B-GGUF-15Matrix
- Modelo base: https://huggingface.co/shashwatai/Hast-v2.1-2B-SFT-GRPO
- Discusiones: https://huggingface.co/shashwatai/Hast-v2.1-2B-GGUF-15Matrix/discussions
- Repositorio de llama.cpp (referencia de ejecucion): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
