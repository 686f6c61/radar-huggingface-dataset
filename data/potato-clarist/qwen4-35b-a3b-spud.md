# Potato-ClariST/Qwen4-35B-A3B-Spud

## Resumen

Qwen4-35B-A3B-Spud es un empaquetado cuantizado del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, publicado por el usuario Potato-ClariST. El repositorio no contiene pesos en formato estandar (safetensors o GGUF), sino archivos propietarios del motor de inferencia Spud, disenado para ejecutar el modelo en local sobre Windows con GPU AMD.

La propuesta del autor es ofrecer una via de despliegue sin conversion a GGUF para hardware AMD consumer, algo poco cubierto por el ecosistema habitual (llama.cpp, vLLM, Ollama), mas orientado a CUDA y a GPUs de datacenter. El repositorio ocupa 67,1 GB e incluye dos variantes de cuantizacion (UD-IQ4_XS y UD-Q4_K_XL), cada una compuesta por un archivo principal `.spud` y una tabla de lookup PLE separada `.spudple`.

Su relevancia es limitada pero especifica: demuestra un formato de cuantizacion alternativo con verificacion de integridad por SHA-256 y un runtime propio para GPU AMD gfx1201 (Radeon RX 9070 XT). No obstante, el repositorio tiene 0 descargas, 1 like, no declara licencia ni idiomas, y depende de un runtime distribuido por separado, lo que lo hace poco adecuado para produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun el nombre del modelo base; detalles de capas y atencion no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B), segun la nomenclatura A3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-IQ4_XS y UD-Q4_K_XL, ambos con tabla PLE en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `.spud` (grafo, tokenizer y pesos principales) + `.spudple` (tabla de lookup PLE); no compatible con GGUF ni Transformers |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, de arquitectura MoE con 35B parametros totales y 3B activos por token, lo que en teoria permite un coste de inferencia cercano al de un modelo denso de 3B manteniendo la capacidad de representacion de uno de 35B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del repositorio no cubre esos detalles y solo describe el proceso de empaquetado.

La innovacion tecnica destacable de este repositorio no esta en el modelo sino en el formato Spud. Los tensores cuantizados se almacenan en una disposicion disenada para el motor Spud, la conversion preserva los pesos codificados y registra checksums para detectar corrupcion. El archivo principal `.spud` incluye el grafo del modelo, el tokenizer y los pesos, mientras que el `.spudple` contiene una tabla de lookup PLE separada (cuantizada en Q8_0) cuyo digest SHA-256 queda registrado en el archivo principal. La verificacion se realiza con `spud-pack.exe verify --model <archivo>.spud`, que lee ambos archivos y comprueba su contenido.

## Capacidades

- Generacion de texto en modo chat, con interfaz grafica (Spud-GUI) y modo navegador (Spud.cmd).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no verificadas en este empaquetado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Verificacion de integridad de pesos mediante SHA-256 y herramienta `spud-pack.exe verify`.

## Casos de uso

- Ejecucion local en Windows con GPU AMD: el caso de uso principal para el que se disena el paquete. Un usuario con una Radeon RX 9070 XT (gfx1201) y CPU con AVX2 puede descargar una de las dos variantes y cargarla directamente en Spud-GUI sin convertir a GGUF, algo que los flujos habituales basados en llama.cpp no cubren de forma nativa en ese hardware.
- Chat interactivo de escritorio: la variante UD-IQ4_XS (42,36 GB de descarga total) permite mantener conversaciones multi-turno en local, con control de memoria desde la propia GUI ("Check memory") para ajustar la longitud de contexto segun la VRAM disponible.
- Chat basado en navegador: arrastrando el archivo `.spud` sobre `Spud.cmd` se levanta una interfaz web local, util para compartir el modelo en una red domestica o de laboratorio sin exponerlo a internet.
- Evaluacion de formatos de cuantizacion alternativos: investigadores interesados en comparar IQ4_XS frente a Q4_K_XL sobre el mismo modelo base y con la misma tabla PLE Q8_0 pueden usar este repositorio como banco de pruebas, midiendo calidad y velocidad con 4,20 GB de diferencia entre variantes.
- Pruebas de integridad de artefactos en pipelines de descarga: el comando `spud-pack.exe verify` y el digest SHA-256 embebido permiten automatizar la comprobacion de descargas en un script de aprovisionamiento de modelos en estaciones de trabajo Windows.
- Prototipado de inferencia MoE en hardware consumer: con 3B parametros activos, el modelo es candidato para experimentar con despliegues MoE de bajo coste por token en equipos de sobremesa, siempre que se acepte la dependencia del runtime Spud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El autor indica que los requisitos de RAM y VRAM dependen de la longitud de contexto y de como Spud coloque los pesos. Como referencia de disco, la variante UD-IQ4_XS requiere 42,36 GB de descarga y la UD-Q4_K_XL 46,56 GB, por lo que el espacio en disco debe ser al menos ese.
- GPU recomendadas: el autor especifica una AMD gfx1201, como la Radeon RX 9070 XT, con driver AMD compatible con HIP 7. No se mencionan GPUs NVIDIA ni de datacenter (A100, H100).
- GPU consumer: si, en el caso concreto de AMD gfx1201. No hay datos para otras GPU consumer.
- CPU: requiere AVX2. El runtime probado es Spud Portable 0.2.1 para Windows 11 x64.
- Opciones de despliegue: exclusivamente el runtime Spud (Spud-GUI.exe, Spud.cmd y spud-pack.exe). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Spud | 35B totales / 3B activos | No disponible | `.spud` + `.spudple` | No disponible | Spud (Windows, AMD) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Ecosistema estandar |
| Alternativas GGUF de modelos MoE de ~30-35B | ~30-35B totales | Variable | GGUF | Variable | llama.cpp, Ollama |
| Alternativas safetensors para vLLM/TGI | ~30-35B totales | Variable | safetensors | Variable | vLLM, TGI |

La comparativa cuantitativa con modelos concretos no esta disponible en la informacion proporcionada. La diferencia clave frente a empaquetados GGUF es el formato propietario y el soporte nativo de GPU AMD gfx1201 en Windows; la contrapartida es la ausencia de compatibilidad con el ecosistema estandar de inferencia.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no se puede asumir permiso de uso comercial; hay que consultar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier despliegue.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue ni calidad por idioma.
- Formato propietario: los archivos `.spud` y `.spudple` no se pueden cargar con GGUF ni con Transformers; obligan a usar el runtime Spud, distribuido por separado y probado solo en Windows 11 x64.
- Dependencia de hardware muy concreta: requiere CPU con AVX2 y GPU AMD gfx1201 con HIP 7; no hay soporte documentado para NVIDIA ni para otras generaciones AMD.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Repositorio sin traccion: 0 descargas y 1 like en el momento de la consulta, creado y actualizado el 2026-12-20, lo que reduce la probabilidad de que los fallos esten contrastados por la comunidad.
- Longitud de contexto desconocida: el propio autor advierte que RAM y VRAM dependen del contexto, sin dar cifras de referencia.
- Herramientas de verificacion limitadas a integridad: `spud-pack.exe verify` comprueba checksums, no la calidad de la cuantizacion ni la correccion de las salidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Potato-ClariST/Qwen4-35B-A3B-Spud
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante UD-IQ4_XS (pesos principales): https://huggingface.co/Potato-ClariST/Qwen4-35B-A3B-Spud/blob/main/UD-IQ4_XS-Q8.spud
- Variante UD-IQ4_XS (tabla PLE): https://huggingface.co/Potato-ClariST/Qwen4-35B-A3B-Spud/blob/main/UD-IQ4_XS-Q8.spudple
- Variante UD-Q4_K_XL (pesos principales): https://huggingface.co/Potato-ClariST/Qwen4-35B-A3B-Spud/blob/main/UD-Q4_K_XL-Q8.spud
- Variante UD-Q4_K_XL (tabla PLE): https://huggingface.co/Potato-ClariST/Qwen4-35B-A3B-Spud/blob/main/UD-Q4_K_XL-Q8.spudple
