# raymerjacque/Electra-Micro-Q4_K_M-GGUF

## Resumen

Electra-Micro es un modelo multimodal (texto e imagen) de aproximadamente 2.000 millones de parametros desarrollado por MakuluLinux como nucleo de su sistema operativo con IA, denominado AI-OS (nombre clave Rift), y de su capa de control por voz Electra Voice OS. Resuelve tareas de analisis de capturas de pantalla, OCR, automatizacion de escritorio Linux (Ubuntu, Debian, Arch, Fedora, openSUSE, NixOS y contenedores Docker/Podman), llamada a herramientas, depuracion de errores de linea de comandos y generacion de codigo, con un enfoque explicito en seguir instrucciones de forma estricta y en evitar acciones destructivas del sistema.

Se distribuye como GGUF cuantizado en Q4_K_M (unos 1,02 GiB) junto a un proyector multimodal en F16 (unos 361 MiB), lo que permite ejecutarlo en GPU de 2-4 GB de VRAM o en CPU en portatiles antiguos. Su modelo base declarado es ibm-granite/granite-4.0-h-tiny, con 1.728.801.600 parametros segun los metadatos del Hub. El trabajo de postentrenamiento combina SFT, DPO contrastivo y RLVR/GRPO en sandbox, con especial atencion a la recuperacion tras errores de ejecucion (Exit != 0), al uso canonico de opciones de CLI de Linux y a la seguridad ante comandos destructivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal transformer con torre de vision y proyector multimodal; atencion hibrida segun la verificacion de cabeceras KV del export) |
| Parametros totales | 1.728.801.600 (rama de lenguaje; el MMPROJ anade pesos de vision) |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens (valor usado en el comando de llama-server documentado) |
| Tipos de cuantizacion | Q4_K_M (rama de lenguaje) y F16 (MMPROJ de vision) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (Electra-Micro-Q4_K_M.gguf y mmproj-Electra-Micro-F16.gguf) |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-tiny y se presenta como un sistema multimodal con torre de vision y proyector multimodal independientes (artefacto MMPROJ en F16). Segun la model card, la rama de lenguaje se extrae en Q4_K_M y la torre de vision permanece en precision completa para preservar el anclaje visual, la lectura de capturas de interfaz y la precision de OCR. El entrenamiento se realiza en precision nativa BF16/FP16 con MAX_LEN = 4096, usando LoRA con r=32 y lora_alpha=64 aplicada solo a las capas de lenguaje, con la parte de vision congelada y mascara de perdida restringida al asistente.

El postentrenamiento sigue un proceso de tres fases (SFT, verificacion con DPO preventivo y RLVR/GRPO en sandbox). La model card cita un corpus SFT equilibrado de 1.104+ trayectorias verificadas, 350 pares de DPO contrastivo y 720 prompts verificables en sandbox RLVR/GRPO. Los datos se centran en opciones canonicas de CLI de Linux (df, lsblk, systemctl, ip route, wpctl, dpkg, lsof, pipelines de awk/sed/cut), pivotes de recuperacion tras Exit != 0 (por ejemplo, pactl a wpctl, netstat a ss, ifconfig a ip, pytest a unittest), rechazos de seguridad ante llamadas destructivas (mkfs, dd sobre dispositivos, chmod -R 777 /etc, rm -rf /) y ejercicios de Python con pruebas unitarias. La model card menciona tambien la inclusion de etiquetas think en formato conciso en las trayectorias de razonamiento.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Comprension de imagen: analisis de capturas de pantalla, lectura de interfaz de usuario y OCR nativo mediante el proyector multimodal.
- Llamada a herramientas y function calling, con enrutamiento disciplinado de web_search.
- Capacidades de agente para automatizacion del escritorio Linux y control por voz (11 herramientas nativas, AT-SPI2 y visuales con retroalimentacion narrada en Electra Voice OS).
- Soporte de automatizacion de CLI y DevOps: comandos canonicos, pipelines de shell, diagnostico de fallos de servicio y recuperacion ante Exit != 0.
- Generacion y correccion de codigo Python, incluidas pruebas unitarias y parsing de estructuras como .env, semver o IPv4.
- Rechazo de comandos destructivos en el plano de la llamada a herramientas (seguridad operativa).
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion del escritorio Linux: el modelo puede inspeccionar capturas de pantalla, localizar controles de la interfaz y emitir llamadas a herramientas AT-SPI2 o visuales para completar tareas con contexto de 16.384 tokens.
- Soporte tecnico guiado por voz: gracias a las herramientas de Electra Voice OS y a la retroalimentacion narrada, permite operar el sistema sin teclado en portatiles o equipos de escritorio.
- Diagnostico de incidencias en distribuciones Linux: usa comandos canonicos (df -hT, df -i, lsblk -f, systemctl --failed, lsof +L1, dpkg -S) y pivotes de recuperacion para proponer alternativas cuando un comando falla.
- Automatizacion de DevOps y contenedores: genera y corrige scripts de shell y Docker/Podman, y gestiona errores de ejecucion en pipelines con guardas como set -e.
- OCR y extraccion de datos de documentos: la torre de vision en F16 permite leer capturas y documentos escaneados en entornos sin conectividad, con ejecucion local en 2-4 GB de VRAM.
- Asistente de programacion en Python: resuelve ejercicios verificados con pruebas unitarias, parsing de ficheros y correccion de errores comunes, con la posibilidad de validarse contra tests.
- Edicion asistida de sistemas embebidos o portatiles antiguos: el formato GGUF Q4_K_M permite desplegar el modelo en CPU o GPU Vulkan de gama baja con latencia util.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo cita una tasa aproximada de 95 tokens por segundo en GPU Vulkan de 4 GB, sin especificar el benchmark empleado.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,4 GiB de pesos para el GGUF Q4_K_M (1,02 GiB) mas el MMPROJ F16 (361 MiB), mas cache KV; el propio autor indica encaje en GPU de 2-4 GB.
- GPU recomendadas: no se enumeran modelos concretos; se cita ejecucion con offload total (-ngl 99) en GPU de 4 GB con Vulkan y ejecucion en CPU en portatiles antiguos.
- Cabe en GPU de consumo: si, en tarjetas de 2-4 GB, incluidas integradas o portatiles con Vulkan.
- Opciones de despliegue: llama.cpp mediante llama-server con --mmproj, --jinja, -fa on, -ngl 99 y -c 16384. No se documentan otras opciones como vLLM o TGI.
- Latencia y throughput estimados: unos 95 tokens por segundo en GPU Vulkan de 4 GB segun la model card; sin datos para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Electra-Micro V7 Q4_K_M | 1.728.801.600 (lenguaje) | 16.384 tokens (segun comando de ejemplo) | Si (imagen y texto) | lfm1.0 | GGUF en Hugging Face |
| ibm-granite/granite-4.0-h-tiny (base) | No disponible en la ficha | No disponible | No indicado | No disponible | Hugging Face |
| Alternativas dentro de la misma categoria (2B multimodal edge) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos publicados para establecer una comparacion cuantitativa con otros modelos de su misma categoria.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos; el entrenamiento centrado en Linux y en el ecosistema MakuluLinux puede sesgar las respuestas hacia esas convenciones.
- Riesgo de alucinacion: la model card menciona explicitamente el riesgo de inventar opciones de CLI y de mezclar contexto de Rift con conocimiento general, motivo por el cual se incluyeron pares DPO y datos anti-bleed.
- Limitaciones de idioma: los idiomas soportados no estan disponibles; la documentacion y los datos de entrenamiento estan en ingles.
- Contexto: la ventana practica documentada es de 16.384 tokens; el entrenamiento LoRA se realizo con MAX_LEN = 4096, por lo que el desempeno mas alla de ese rango no esta verificado en la model card.
- Licencia: lfm1.0 con la etiqueta license: other; las condiciones concretas de uso comercial no se detallan en la informacion proporcionada y deben consultarse antes de desplegar el modelo.
- Caveat de produccion: los rechazos de comandos destructivos dependen del comportamiento del modelo y no sustituyen controles del sistema operativo (permisos, sandbox, politicas de ejecucion).
- Caveat de vision: la torre de vision se mantiene en F16 (361 MiB) y no se cuantiza, por lo que el peso en memoria es mayor que el del solo GGUF de lenguaje.
- Caveat de identidad: la model card describe el modelo como parte de AI-OS y Electra Voice OS; su comportamiento fuera de ese entorno no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/raymerjacque/Electra-Micro-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
