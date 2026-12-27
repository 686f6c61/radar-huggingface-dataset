# wang-yang/neutrino2-mini-offline

## Resumen

Neutrino2-mini-offline es un paquete no oficial que permite ejecutar el modelo Neutrino-2 de Fermion Research sin conexión a la red en Macs con Apple Silicon. Lo publica el usuario wang-yang en Hugging Face e incluye los pesos del modelo, un borrador DFlash2 para decodificación especulativa y un entorno de ejecución Splash autocontenido con su propio Python. Requiere macOS 26 o posterior y unos 6 GB de disco; el autor indica haberlo probado en un Mac mini M4 de 16 GB con resultados de 31-50 tok/s en prompts cortos.

El modelo subyacente, Neutrino-2, es un modelo de generación de texto multilingüe (chino e inglés) que la model card presenta como MoE por su referencia a activación de expertos. El paquete resulta relevante porque ofrece una alternativa de despliegue local y sin red para hardware Apple Silicon, una combinación poco habitual en el ecosistema de modelos abiertos.

La licencia de los pesos es la Fermion Community License 1.1, que permite uso personal no comercial, investigación y educación, pero exige a las empresas revisar las secciones 1 y 2. El paquete no está afiliado ni respaldado por Fermion Research.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona activacion de expertos, indicio de MoE, sin detallar la arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 16384 tokens por defecto (configurable mediante la variable de entorno CTX) |
| Tipos de cuantizacion | No disponible (pesos en formato propietario `neutrino-2-mac.weights`; no se indica cuantizacion) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Fermion Community License 1.1 |
| Formato de pesos | `neutrino-2-mac.weights` (formato propio del runtime Splash); el repo usa safetensors como tag general |

## Arquitectura y entrenamiento

La model card del paquete no detalla la arquitectura interna de Neutrino-2. La única referencia tecnica es que el runtime utiliza `precise::tanh` en la activacion de expertos, lo que confirma la presencia de una capa de expertos (MoE), aunque no se especifican numero de expertos, parametros totales ni activos. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo etapas de RLHF o DPO.

El componente tecnico distintivo del paquete es la decodificacion especulativa mediante un borrador DFlash2 (procedente de incoai/Inkling-2-Mini-DFlash2, bajo Apache 2.0), que acelera la generacion. El runtime Splash 1.9.2 se compila con soporte para Neutrino-2 y añade un parche (`fv51-tanh-nan.patch`) para evitar que la implementacion rapida de `tanh` en Metal devuelva NaN con entradas grandes. Los pesos del modelo y del borrador no se modifican respecto a sus fuentes originales.

## Capacidades

- Generacion de texto en chino e ingles.
- Despliegue completamente offline: no requiere conexion de red una vez extraido el paquete.
- API compatible con OpenAI en `http://127.0.0.1:8000`, con pagina de chat integrada.
- Integracion con el cliente pi (https://pi.dev) mediante `neutrino.sh`, que arranca el servidor y abre la sesion.
- Decodificacion especulativa con borrador DFlash2 para aumentar el rendimiento.
- Configuracion ajustable por variables de entorno: CTX (contexto, 16384 por defecto), MEM (10G), DISK (4G) y HOST.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Asistente de texto local en Mac de sobremesa: con la API compatible con OpenAI en localhost, cualquier cliente que hable ese protocolo puede usarlo en un Mac mini M4 de 16 GB sin salida a internet, lo que resulta adecuado para entornos con requisitos de privacidad o sin conectividad.
- Entornos aislados o air-gapped: el paquete incluye pesos, runtime y Python propios, de modo que se puede copiar por USB a un equipo sin red y arrancar con `./start.sh`, verificando la integridad con `shasum -a 256 -c SHA256SUMS`.
- Prototipado de aplicaciones de chat en Apple Silicon: la pagina de chat integrada y la API permiten probar flujos conversacionales con una ventana de 16K tokens sin configurar servidores externos.
- Uso educativo e investigacion: la licencia permite investigacion y educacion de forma gratuita, por lo que es adecuado para cursos o estudios sobre decodificacion especulativa en hardware de consumo.
- Evaluacion de decodificacion especulativa: al incluir el borrador DFlash2 y el footer de velocidad de pi (`splash-pi-speed.ts`), sirve para medir el impacto de la especulacion en tokens por segundo sobre un Mac concreto.
- Desarrollo de integraciones con clientes locales: al exponer una API OpenAI-compatible, se puede conectar a herramientas existentes (editores, scripts) ejecutando todo en la misma maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento indicada por el autor es de 31-50 tok/s en prompts cortos sobre un Mac mini M4 de 16 GB.

## Requisitos de hardware

- Plataforma: Macs con Apple Silicon y macOS 26 o posterior.
- Disco: aproximadamente 6 GB para el paquete completo (el runtime permite configurar DISK, 4G por defecto).
- Memoria: 10G por defecto via variable MEM; los requisitos minimos no estan detallados.
- Prueba de referencia del autor: Mac mini M4 de 16 GB, 31-50 tok/s en prompts cortos.
- Compatibilidad con GPU consumer NVIDIA, VRAM estimada y opciones de despliegue como vLLM, llama.cpp, Ollama o TGI: no disponibles; el unico runtime incluido es Splash para Apple Silicon.
- Latencia: no disponible (solo se documenta throughput en tokens por segundo).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parametros que permitan una comparativa cuantitativa con otros modelos. Los modelos potencialmente comparables de la misma categoria (despliegue local en Apple Silicon) no aparecen en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neutrino2-mini-offline | No disponible | 16384 tokens | 31-50 tok/s en M4 16 GB (prompts cortos) | Fermion Community License 1.1 | Paquete local en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El paquete solo funciona en Apple Silicon con macOS 26 o posterior; no es portable a Linux ni a GPUs NVIDIA.
- Solo soporta chino e ingles; no se documentan otros idiomas.
- Riesgo de alucinacion no evaluado: no hay benchmarks publicados que permitan estimarlo.
- La licencia Fermion Community License 1.1 restringe el uso comercial de empresas (secciones 1 y 2); el uso personal no comercial, la investigacion y la educacion son gratuitos.
- Es un paquete no oficial sin afiliacion ni respaldo de Fermion Research.
- Los pesos usan un formato propietario (`neutrino-2-mac.weights`) que impide su uso fuera del runtime Splash incluido.
- El parche `fv51-tanh-nan.patch` indica que la implementacion rapida de `tanh` en Metal producia NaN; conviene usar la configuracion de precision incluida y no sustituirla sin verificar.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no debe asumirse que las tenga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wang-yang/neutrino2-mini-offline
- Modelo base Neutrino-2: https://huggingface.co/FermionResearch/Neutrino-2
- Borrador DFlash2 (Inkling-2-Mini-DFlash2): https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime Splash: https://github.com/incoai/splash
- Pull request de Splash con soporte para Neutrino-2 (PR #1489, commit c9b504d): https://github.com/incoai/splash/pull/1489
- Cliente pi: https://pi.dev
